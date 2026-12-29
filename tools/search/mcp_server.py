"""A small MCP server that lists, searches and reads Markdown documents.

It speaks the Model Context Protocol revision 2026-07-28 over stdio
(newline-delimited JSON-RPC 2.0) and also answers the older ``initialize``
handshake, so clients that have not moved to per-request metadata still work.
Only the Python standard library is used. Standard output carries protocol
messages only; diagnostics go to standard error.
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import sys
from pathlib import Path
from typing import Callable, Optional, TextIO
from urllib.parse import quote, unquote

import docsearch
import ollama_models

LOG = logging.getLogger("mcp_server")

PROTOCOL_VERSION = "2026-07-28"
LEGACY_PROTOCOL_VERSION = "2025-11-25"
VERSION_KEY = "io.modelcontextprotocol/protocolVersion"
SERVER_INFO_KEY = "io.modelcontextprotocol/serverInfo"
SERVER_INFO = {"name": "markdown-search", "version": "0.1.0"}
CAPABILITIES = {"tools": {}, "resources": {}}
INSTRUCTIONS = (
    "Search Markdown documents with search_documents and read only the matching "
    "sections instead of whole files: pass a path and heading to get_document. "
    "Use list_documents to see which files exist."
)
CACHE_FIELDS = {"ttlMs": 0, "cacheScope": "private"}
URI_PREFIX = "doc:///"
MARKDOWN_MIME_TYPE = "text/markdown"
MODEL_NONE = "none"
DEFAULT_MODEL = "nomic"
SCORE_DIGITS = 4

PARSE_ERROR = -32700
INVALID_REQUEST = -32600
METHOD_NOT_FOUND = -32601
INVALID_PARAMS = -32602
INTERNAL_ERROR = -32603
UNSUPPORTED_PROTOCOL_VERSION = -32022

READ_ONLY = {"readOnlyHint": True, "openWorldHint": False}
TOOLS = [
    {
        "name": "search_documents",
        "title": "Search documents",
        "description": (
            "Search the Markdown documents and return the best matching sections, "
            "each with its file path and heading. Combines keyword and "
            "embedding search."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "What to look for."},
                "limit": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": docsearch.MAX_LIMIT,
                    "default": docsearch.DEFAULT_LIMIT,
                    "description": "Maximum number of sections to return.",
                },
            },
            "required": ["query"],
        },
        "annotations": READ_ONLY,
    },
    {
        "name": "get_document",
        "title": "Get document",
        "description": (
            "Return a Markdown document by its relative path, or only the "
            "sections whose heading contains the given text."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Relative path, as returned by search or list.",
                },
                "heading": {
                    "type": "string",
                    "description": "Return only sections whose heading contains this.",
                },
            },
            "required": ["path"],
        },
        "annotations": READ_ONLY,
    },
    {
        "name": "list_documents",
        "title": "List documents",
        "description": "List the relative paths of the available Markdown documents.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "folder": {
                    "type": "string",
                    "description": "Only list documents under this folder.",
                }
            },
        },
        "annotations": READ_ONLY,
    },
]


class RpcError(Exception):
    """A JSON-RPC protocol error, returned to the client as an error response."""

    def __init__(self, code: int, message: str, data: Optional[dict] = None) -> None:
        super().__init__(message)
        self.code = code
        self.data = data


class ToolError(Exception):
    """A tool failure the model can act on, returned as an ``isError`` result."""


def _error_reply(request_id: object, error: RpcError) -> dict:
    body: dict = {"code": error.code, "message": str(error)}
    if error.data is not None:
        body["data"] = error.data
    return {"jsonrpc": "2.0", "id": request_id, "error": body}


def _text_result(text: str, **extra: object) -> dict:
    return {"content": [{"type": "text", "text": text}], **extra}


def _string_argument(arguments: dict, key: str, required: bool = False) -> Optional[str]:
    value = arguments.get(key)
    if value is None and not required:
        return None
    if not isinstance(value, str) or not value.strip():
        raise ToolError(f"{key} must be a non-empty string")
    return value


def _limit_argument(arguments: dict) -> int:
    limit = arguments.get("limit", docsearch.DEFAULT_LIMIT)
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise ToolError("limit must be an integer")
    if not 1 <= limit <= docsearch.MAX_LIMIT:
        raise ToolError(f"limit must be between 1 and {docsearch.MAX_LIMIT}")
    return limit


class McpServer:
    """Handles one JSON-RPC message at a time for a folder of documents."""

    def __init__(self, root: Path, index: docsearch.SearchIndex) -> None:
        self.root = root
        self.index = index
        self._legacy = False
        self._methods: dict[str, Callable[[dict], dict]] = {
            "server/discover": self._discover,
            "ping": lambda params: {},
            "tools/list": lambda params: {"tools": TOOLS, **CACHE_FIELDS},
            "tools/call": self._call_tool,
            "resources/list": self._list_resources,
            "resources/read": self._read_resource,
        }
        self._tools: dict[str, Callable[[dict], dict]] = {
            "search_documents": self._search_documents,
            "get_document": self._get_document,
            "list_documents": self._list_documents,
        }

    def handle(self, message: object) -> Optional[dict]:
        """Return the reply for a message, or None for a notification."""
        if not isinstance(message, dict):
            return _error_reply(None, RpcError(INVALID_REQUEST, "expected an object"))
        request_id = message.get("id")
        method = message.get("method")
        if not isinstance(method, str):
            return _error_reply(request_id, RpcError(INVALID_REQUEST, "no method"))
        if "id" not in message:
            return None
        params = message.get("params") or {}
        try:
            if not isinstance(params, dict):
                raise RpcError(INVALID_PARAMS, "params must be an object")
            if method == "initialize":
                result = self._initialize(params)
            else:
                handler = self._methods.get(method)
                if handler is None:
                    raise RpcError(METHOD_NOT_FOUND, f"unknown method: {method}")
                self._check_version(params)
                result = {"resultType": "complete", **handler(params)}
        except RpcError as error:
            return _error_reply(request_id, error)
        return {"jsonrpc": "2.0", "id": request_id, "result": result}

    def _check_version(self, params: dict) -> None:
        meta = params.get("_meta")
        version = meta.get(VERSION_KEY) if isinstance(meta, dict) else None
        if version is None and self._legacy:
            return
        if version is None:
            raise RpcError(INVALID_PARAMS, f"missing _meta[{VERSION_KEY!r}]")
        if version != PROTOCOL_VERSION:
            raise RpcError(
                UNSUPPORTED_PROTOCOL_VERSION,
                f"unsupported protocol version: {version}",
                {"supported": [PROTOCOL_VERSION], "requested": version},
            )

    def _initialize(self, params: dict) -> dict:
        self._legacy = True
        return {
            "protocolVersion": LEGACY_PROTOCOL_VERSION,
            "capabilities": CAPABILITIES,
            "serverInfo": SERVER_INFO,
            "instructions": INSTRUCTIONS,
        }

    def _discover(self, params: dict) -> dict:
        return {
            "supportedVersions": [PROTOCOL_VERSION],
            "capabilities": CAPABILITIES,
            "instructions": INSTRUCTIONS,
            "_meta": {SERVER_INFO_KEY: SERVER_INFO},
            **CACHE_FIELDS,
        }

    def _call_tool(self, params: dict) -> dict:
        tool = self._tools.get(params.get("name")) if isinstance(
            params.get("name"), str
        ) else None
        if tool is None:
            raise RpcError(INVALID_PARAMS, f"unknown tool: {params.get('name')!r}")
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            raise RpcError(INVALID_PARAMS, "arguments must be an object")
        try:
            return tool(arguments)
        except (ToolError, docsearch.DocumentError) as error:
            return _text_result(str(error), isError=True)

    def _search_documents(self, arguments: dict) -> dict:
        query = _string_argument(arguments, "query", required=True)
        result = self.index.search(query, _limit_argument(arguments))
        hits = [
            {
                "path": hit.chunk.path,
                "heading": hit.chunk.heading,
                "score": round(hit.score, SCORE_DIGITS),
                "text": hit.chunk.text,
            }
            for hit in result.hits
        ]
        structured = {"mode": result.mode, "results": hits}
        if not hits:
            return _text_result(f"No matches for {query!r}.", structuredContent=structured)
        lines = [f"Search mode: {result.mode}"]
        for number, hit in enumerate(hits, start=1):
            title = hit["path"] + (f" > {hit['heading']}" if hit["heading"] else "")
            lines.append(f"[{number}] {title}\n{hit['text']}")
        return _text_result("\n\n".join(lines), structuredContent=structured)

    def _get_document(self, arguments: dict) -> dict:
        path = _string_argument(arguments, "path", required=True)
        heading = _string_argument(arguments, "heading")
        if heading is None:
            return _text_result(docsearch.read_document(self.root, path))
        return _text_result(docsearch.read_section(self.root, path, heading))

    def _list_documents(self, arguments: dict) -> dict:
        folder = _string_argument(arguments, "folder")
        documents = docsearch.list_documents(self.root)
        if folder is not None:
            prefix = folder.replace("\\", "/").strip("/") + "/"
            documents = [name for name in documents if name.startswith(prefix)]
        text = "\n".join(documents) if documents else "No documents found."
        return _text_result(text, structuredContent={"documents": documents})

    def _list_resources(self, params: dict) -> dict:
        resources = [
            {
                "uri": URI_PREFIX + quote(path),
                "name": path,
                "mimeType": MARKDOWN_MIME_TYPE,
            }
            for path in docsearch.list_documents(self.root)
        ]
        return {"resources": resources, **CACHE_FIELDS}

    def _read_resource(self, params: dict) -> dict:
        uri = params.get("uri")
        if not isinstance(uri, str) or not uri.startswith(URI_PREFIX):
            raise RpcError(INVALID_PARAMS, f"unsupported resource uri: {uri!r}")
        try:
            text = docsearch.read_document(self.root, unquote(uri[len(URI_PREFIX) :]))
        except docsearch.DocumentError as error:
            raise RpcError(INVALID_PARAMS, str(error)) from error
        content = {"uri": uri, "mimeType": MARKDOWN_MIME_TYPE, "text": text}
        return {"contents": [content], **CACHE_FIELDS}


def _write(stdout: TextIO, reply: dict) -> None:
    stdout.write(json.dumps(reply) + "\n")
    stdout.flush()


def serve(server: McpServer, stdin: TextIO, stdout: TextIO) -> None:
    """Answer newline-delimited JSON-RPC messages until input ends."""
    for line in stdin:
        if not line.strip():
            continue
        message: object = None
        try:
            message = json.loads(line)
            reply = server.handle(message)
        except ValueError:
            reply = _error_reply(None, RpcError(PARSE_ERROR, "invalid JSON"))
        except Exception:  # keep serving; report the failure to the client
            LOG.exception("unhandled error")
            request_id = message.get("id") if isinstance(message, dict) else None
            reply = _error_reply(request_id, RpcError(INTERNAL_ERROR, "internal error"))
        if reply is not None:
            _write(stdout, reply)


def _folder(value: str) -> Path:
    path = Path(value)
    if not path.is_dir():
        raise argparse.ArgumentTypeError(f"not a folder: {value}")
    return path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--root", type=_folder, default=".", help="folder of Markdown files (default .)"
    )
    parser.add_argument(
        "--model",
        choices=[MODEL_NONE, *ollama_models.MODELS],
        default=DEFAULT_MODEL,
        help="embedding model, or none for keyword search only (default nomic)",
    )
    parser.add_argument(
        "--host",
        default=os.environ.get("OLLAMA_HOST", ""),
        help="Ollama address; defaults to OLLAMA_HOST or 127.0.0.1:11434",
    )
    parser.add_argument(
        "--cache", type=Path, help="file that stores embeddings between runs"
    )
    parser.add_argument(
        "--autostart",
        action="store_true",
        help="start the Ollama server on the first search if it is not running",
    )
    return parser


def _autostart(host: str) -> Callable[[], None]:
    def prepare() -> None:
        path = ollama_models.find_ollama()
        if path is None:
            raise ollama_models.OllamaError("Ollama is not installed")
        ollama_models.ensure_server(host, path)

    return prepare


def build_index(args: argparse.Namespace) -> docsearch.SearchIndex:
    """Create the search index described by the command-line arguments."""
    embedder = None
    if args.model != MODEL_NONE:
        host = ollama_models.normalize_host(args.host)
        prepare = _autostart(host) if args.autostart else None
        embedder = docsearch.OllamaEmbedder(
            host, ollama_models.MODELS[args.model], prepare
        )
    return docsearch.SearchIndex(args.root, embedder, args.cache)


def main(
    argv: Optional[list[str]] = None,
    stdin: Optional[TextIO] = None,
    stdout: Optional[TextIO] = None,
) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(stream=sys.stderr, level=logging.INFO)
    if stdin is None:
        sys.stdin.reconfigure(encoding="utf-8")
    server = McpServer(args.root, build_index(args))
    try:
        serve(server, stdin or sys.stdin, stdout or sys.stdout)
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
