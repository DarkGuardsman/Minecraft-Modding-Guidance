"""Tests for mcp_server: the MCP 2026-07-28 stdio server over docsearch."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from pathlib import Path
from typing import Optional

import docsearch
import mcp_server

VERSION_KEY = "io.modelcontextprotocol/protocolVersion"
SERVER_INFO_KEY = "io.modelcontextprotocol/serverInfo"


def request(method: str, params: Optional[dict] = None, version: Optional[str] = None):
    """Build a request carrying the per-request protocol version."""
    meta = {VERSION_KEY: version or mcp_server.PROTOCOL_VERSION}
    return {
        "jsonrpc": "2.0",
        "id": 7,
        "method": method,
        "params": {**(params or {}), "_meta": meta},
    }


class ServerTestCase(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.write("guide.md", "# Guide\nintro text\n## Build\nrun spotlessApply\n")
        self.write("docs/dev.md", "# Dev\nmore forge details\n")
        self.server = mcp_server.McpServer(self.root, docsearch.SearchIndex(self.root))

    def write(self, name: str, text: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def call(self, name: str, arguments: Optional[dict] = None) -> dict:
        reply = self.server.handle(
            request("tools/call", {"name": name, "arguments": arguments or {}})
        )
        self.assertNotIn("error", reply)
        return reply["result"]


class ProtocolTest(ServerTestCase):
    def test_discover_reports_versions_capabilities_and_identity(self) -> None:
        reply = self.server.handle(request("server/discover"))
        result = reply["result"]
        self.assertEqual(7, reply["id"])
        self.assertEqual("2.0", reply["jsonrpc"])
        self.assertEqual("complete", result["resultType"])
        self.assertEqual([mcp_server.PROTOCOL_VERSION], result["supportedVersions"])
        self.assertEqual({"tools": {}, "resources": {}}, result["capabilities"])
        self.assertIn("name", result["_meta"][SERVER_INFO_KEY])
        self.assertIn("version", result["_meta"][SERVER_INFO_KEY])
        self.assertIn("search_documents", result["instructions"])

    def test_cacheable_results_carry_ttl_and_scope(self) -> None:
        result = self.server.handle(request("tools/list"))["result"]
        self.assertIn("ttlMs", result)
        self.assertIn(result["cacheScope"], ("public", "private"))

    def test_missing_protocol_version_is_invalid_params(self) -> None:
        message = {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}
        reply = self.server.handle(message)
        self.assertEqual(mcp_server.INVALID_PARAMS, reply["error"]["code"])

    def test_unsupported_version_lists_supported_ones(self) -> None:
        reply = self.server.handle(request("tools/list", version="1999-01-01"))
        error = reply["error"]
        self.assertEqual(mcp_server.UNSUPPORTED_PROTOCOL_VERSION, error["code"])
        self.assertEqual([mcp_server.PROTOCOL_VERSION], error["data"]["supported"])
        self.assertEqual("1999-01-01", error["data"]["requested"])

    def test_unknown_method_keeps_request_id(self) -> None:
        reply = self.server.handle(request("nope/nothing"))
        self.assertEqual(mcp_server.METHOD_NOT_FOUND, reply["error"]["code"])
        self.assertEqual(7, reply["id"])

    def test_notification_gets_no_reply(self) -> None:
        message = {"jsonrpc": "2.0", "method": "notifications/cancelled", "params": {}}
        self.assertIsNone(self.server.handle(message))

    def test_non_object_message_is_invalid_request(self) -> None:
        reply = self.server.handle([1, 2])
        self.assertEqual(mcp_server.INVALID_REQUEST, reply["error"]["code"])
        self.assertIsNone(reply["id"])

    def test_ping_returns_empty_complete_result(self) -> None:
        result = self.server.handle(request("ping"))["result"]
        self.assertEqual({"resultType": "complete"}, result)


class LegacyInitializeTest(ServerTestCase):
    def test_initialize_returns_session_style_result(self) -> None:
        message = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-11-25",
                "capabilities": {},
                "clientInfo": {"name": "c", "version": "1"},
            },
        }
        result = self.server.handle(message)["result"]
        self.assertEqual("2025-11-25", result["protocolVersion"])
        self.assertEqual({"tools": {}, "resources": {}}, result["capabilities"])
        self.assertIn("name", result["serverInfo"])

    def test_requests_without_meta_work_after_initialize(self) -> None:
        self.server.handle(
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {"protocolVersion": "2025-11-25"},
            }
        )
        reply = self.server.handle(
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
        )
        self.assertEqual(3, len(reply["result"]["tools"]))


class ToolsTest(ServerTestCase):
    def test_lists_three_tools_with_object_schemas(self) -> None:
        tools = self.server.handle(request("tools/list"))["result"]["tools"]
        self.assertEqual(
            ["get_document", "list_documents", "search_documents"],
            sorted(t["name"] for t in tools),
        )
        for tool in tools:
            self.assertEqual("object", tool["inputSchema"]["type"])
            self.assertTrue(tool["description"])
            self.assertTrue(tool["annotations"]["readOnlyHint"])

    def test_search_documents_returns_text_and_structured_hits(self) -> None:
        result = self.call("search_documents", {"query": "spotlessApply"})
        self.assertNotIn("isError", result)
        self.assertEqual("complete", result["resultType"])
        structured = result["structuredContent"]
        self.assertEqual("keyword", structured["mode"])
        hit = structured["results"][0]
        self.assertEqual("guide.md", hit["path"])
        self.assertEqual("Guide > Build", hit["heading"])
        self.assertIn("spotlessApply", hit["text"])
        self.assertIn("score", hit)
        self.assertEqual("text", result["content"][0]["type"])
        self.assertIn("guide.md", result["content"][0]["text"])

    def test_search_documents_honours_limit(self) -> None:
        self.write("a.md", "# A\nforge\n")
        self.write("b.md", "# B\nforge\n")
        result = self.call("search_documents", {"query": "forge", "limit": 1})
        self.assertEqual(1, len(result["structuredContent"]["results"]))

    def test_search_documents_without_hits_says_so(self) -> None:
        result = self.call("search_documents", {"query": "zzzzz"})
        self.assertEqual([], result["structuredContent"]["results"])
        self.assertIn("No matches", result["content"][0]["text"])

    def test_search_documents_requires_a_query(self) -> None:
        for arguments in ({}, {"query": ""}, {"query": 5}):
            result = self.call("search_documents", arguments)
            self.assertTrue(result["isError"], arguments)

    def test_search_documents_rejects_bad_limit(self) -> None:
        for limit in (0, 999, "x", True):
            result = self.call("search_documents", {"query": "a", "limit": limit})
            self.assertTrue(result["isError"], limit)

    def test_get_document_returns_whole_file(self) -> None:
        result = self.call("get_document", {"path": "docs/dev.md"})
        self.assertEqual("# Dev\nmore forge details\n", result["content"][0]["text"])

    def test_get_document_can_return_one_section(self) -> None:
        result = self.call("get_document", {"path": "guide.md", "heading": "Build"})
        text = result["content"][0]["text"]
        self.assertIn("spotlessApply", text)
        self.assertNotIn("intro text", text)

    def test_get_document_reports_missing_and_escaping_paths(self) -> None:
        for path in ("missing.md", "../x.md", "guide.txt"):
            result = self.call("get_document", {"path": path})
            self.assertTrue(result["isError"], path)

    def test_get_document_requires_a_path(self) -> None:
        self.assertTrue(self.call("get_document", {})["isError"])

    def test_list_documents_returns_relative_paths(self) -> None:
        result = self.call("list_documents")
        self.assertEqual(
            ["docs/dev.md", "guide.md"], result["structuredContent"]["documents"]
        )
        self.assertIn("guide.md", result["content"][0]["text"])

    def test_list_documents_can_filter_by_folder(self) -> None:
        result = self.call("list_documents", {"folder": "docs"})
        self.assertEqual(["docs/dev.md"], result["structuredContent"]["documents"])

    def test_unknown_tool_is_invalid_params(self) -> None:
        reply = self.server.handle(request("tools/call", {"name": "nope"}))
        self.assertEqual(mcp_server.INVALID_PARAMS, reply["error"]["code"])

    def test_call_without_name_is_invalid_params(self) -> None:
        reply = self.server.handle(request("tools/call", {}))
        self.assertEqual(mcp_server.INVALID_PARAMS, reply["error"]["code"])


class ResourcesTest(ServerTestCase):
    def test_lists_documents_as_markdown_resources(self) -> None:
        result = self.server.handle(request("resources/list"))["result"]
        resources = {r["uri"]: r for r in result["resources"]}
        self.assertEqual({"doc:///guide.md", "doc:///docs/dev.md"}, set(resources))
        self.assertEqual("text/markdown", resources["doc:///guide.md"]["mimeType"])
        self.assertEqual("guide.md", resources["doc:///guide.md"]["name"])

    def test_reads_a_resource_as_text(self) -> None:
        reply = self.server.handle(
            request("resources/read", {"uri": "doc:///docs/dev.md"})
        )
        content = reply["result"]["contents"][0]
        self.assertEqual("doc:///docs/dev.md", content["uri"])
        self.assertEqual("text/markdown", content["mimeType"])
        self.assertIn("forge", content["text"])

    def test_unknown_or_escaping_resource_is_invalid_params(self) -> None:
        for uri in ("doc:///missing.md", "doc:///../x.md", "file:///guide.md", 5):
            reply = self.server.handle(request("resources/read", {"uri": uri}))
            self.assertEqual(mcp_server.INVALID_PARAMS, reply["error"]["code"], uri)


class ServeTest(ServerTestCase):
    def run_serve(self, lines: list[str]) -> list[dict]:
        out = io.StringIO()
        mcp_server.serve(self.server, io.StringIO("\n".join(lines) + "\n"), out)
        output = out.getvalue()
        self.assertTrue(output == "" or output.endswith("\n"))
        return [json.loads(line) for line in output.splitlines()]

    def test_each_request_gets_one_line_reply(self) -> None:
        replies = self.run_serve(
            [json.dumps(request("ping")), json.dumps(request("server/discover"))]
        )
        self.assertEqual(2, len(replies))
        self.assertIn("supportedVersions", replies[1]["result"])

    def test_invalid_json_gets_parse_error_and_loop_continues(self) -> None:
        replies = self.run_serve(["{not json", json.dumps(request("ping"))])
        self.assertEqual(mcp_server.PARSE_ERROR, replies[0]["error"]["code"])
        self.assertIsNone(replies[0]["id"])
        self.assertIn("result", replies[1])

    def test_blank_lines_and_notifications_produce_no_output(self) -> None:
        note = {"jsonrpc": "2.0", "method": "notifications/initialized"}
        self.assertEqual([], self.run_serve(["", "   ", json.dumps(note)]))

    def test_non_ascii_text_stays_on_one_line(self) -> None:
        self.write("uni.md", "# Ünï\ntext with\u2028separator\n")
        replies = self.run_serve(
            [json.dumps(request("resources/read", {"uri": "doc:///uni.md"}))]
        )
        self.assertIn("separator", replies[0]["result"]["contents"][0]["text"])

    def test_handler_crash_becomes_internal_error(self) -> None:
        def boom(_message: dict) -> dict:
            raise RuntimeError("kaboom")

        self.server.handle = boom  # type: ignore[method-assign]
        replies = self.run_serve([json.dumps(request("ping"))])
        self.assertEqual(mcp_server.INTERNAL_ERROR, replies[0]["error"]["code"])
        self.assertEqual(7, replies[0]["id"])


class MainTest(unittest.TestCase):
    def test_missing_root_exits_nonzero(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            mcp_server.main(["--root", "definitely-not-a-folder-xyz"])
        self.assertNotEqual(0, raised.exception.code)

    def test_unknown_model_exits_nonzero(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(SystemExit) as raised:
                mcp_server.main(["--root", folder, "--model", "nope"])
        self.assertNotEqual(0, raised.exception.code)

    def test_serves_requests_from_given_streams(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "a.md").write_text("# A\nalpha\n", encoding="utf-8")
            out = io.StringIO()
            code = mcp_server.main(
                ["--root", folder, "--model", "none"],
                stdin=io.StringIO(json.dumps(request("tools/list")) + "\n"),
                stdout=out,
            )
        self.assertEqual(0, code)
        self.assertEqual(3, len(json.loads(out.getvalue())["result"]["tools"]))

    def test_model_none_builds_keyword_only_index(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            args = mcp_server.build_parser().parse_args(["--root", folder, "--model", "none"])
            index = mcp_server.build_index(args)
        self.assertIsNone(index.embedder)

    def test_model_alias_builds_ollama_embedder(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            args = mcp_server.build_parser().parse_args(
                ["--root", folder, "--model", "bge-m3", "--host", "127.0.0.1:1"]
            )
            index = mcp_server.build_index(args)
        self.assertEqual("bge-m3", index.embedder.name)


if __name__ == "__main__":
    unittest.main()
