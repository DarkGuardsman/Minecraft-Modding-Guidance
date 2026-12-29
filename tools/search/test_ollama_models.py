"""Tests for ollama_models, using a local fake Ollama HTTP server."""

from __future__ import annotations

import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

import ollama_models


class FakeOllamaHandler(BaseHTTPRequestHandler):
    """Serves the three endpoints the tool uses and records embed calls."""

    def do_GET(self) -> None:
        if self.path == "/api/version":
            self._send({"version": "0.0.0"})
        elif self.path == "/api/tags":
            self._send({"models": [{"name": "bge-m3:latest"}, {"name": "other:7b"}]})
        else:
            self.send_error(404)

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        if self.path == "/api/embed":
            self.server.embed_calls.append(body)
            self._send({"embeddings": [[0.1, 0.2, 0.3]]})
        else:
            self.send_error(404)

    def _send(self, payload: dict) -> None:
        data = json.dumps(payload).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args: object) -> None:
        """Silence request logging."""


class FakeServerTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.server = HTTPServer(("127.0.0.1", 0), FakeOllamaHandler)
        self.server.embed_calls = []
        self.host = f"http://127.0.0.1:{self.server.server_port}"
        thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)


class ResolveModelsTest(unittest.TestCase):
    def test_no_names_selects_all_models(self) -> None:
        self.assertEqual(
            ["nomic-embed-text", "bge-m3"], ollama_models.resolve_models([])
        )

    def test_all_selects_all_models(self) -> None:
        self.assertEqual(
            ["nomic-embed-text", "bge-m3"], ollama_models.resolve_models(["all"])
        )

    def test_single_alias_maps_to_ollama_tag(self) -> None:
        self.assertEqual(["nomic-embed-text"], ollama_models.resolve_models(["nomic"]))

    def test_unknown_name_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            ollama_models.resolve_models(["nope"])


class NormalizeHostTest(unittest.TestCase):
    def test_bare_host_gets_scheme_and_default_port(self) -> None:
        self.assertEqual("http://example:11434", ollama_models.normalize_host("example"))

    def test_host_with_port_keeps_port(self) -> None:
        self.assertEqual(
            "http://example:9999", ollama_models.normalize_host("example:9999")
        )

    def test_bind_all_address_becomes_loopback(self) -> None:
        self.assertEqual(
            "http://127.0.0.1:11434", ollama_models.normalize_host("0.0.0.0")
        )

    def test_empty_value_uses_default(self) -> None:
        self.assertEqual("http://127.0.0.1:11434", ollama_models.normalize_host(""))


class ServerClientTest(FakeServerTestCase):
    def test_server_is_up_when_version_answers(self) -> None:
        self.assertTrue(ollama_models.server_is_up(self.host))

    def test_server_is_down_when_nothing_listens(self) -> None:
        self.assertFalse(ollama_models.server_is_up("http://127.0.0.1:1"))

    def test_installed_models_strips_latest_suffix(self) -> None:
        self.assertEqual(
            {"bge-m3", "other:7b"}, ollama_models.installed_models(self.host)
        )

    def test_warm_sends_keep_alive_and_returns_dimensions(self) -> None:
        dims = ollama_models.warm(self.host, "bge-m3", "30m")
        self.assertEqual(3, dims)
        self.assertEqual("30m", self.server.embed_calls[0]["keep_alive"])
        self.assertEqual("bge-m3", self.server.embed_calls[0]["model"])

    def test_unload_sends_zero_keep_alive(self) -> None:
        ollama_models.unload(self.host, "bge-m3")
        self.assertEqual(0, self.server.embed_calls[0]["keep_alive"])

    def test_ensure_server_does_not_launch_when_already_up(self) -> None:
        launched = []
        started = ollama_models.ensure_server(
            self.host, "ollama", 1, popen=lambda *a, **k: launched.append(a)
        )
        self.assertFalse(started)
        self.assertEqual([], launched)

    def test_ensure_server_times_out_when_server_never_starts(self) -> None:
        with self.assertRaises(ollama_models.OllamaError):
            ollama_models.ensure_server(
                "http://127.0.0.1:1",
                "ollama",
                0,
                popen=lambda *a, **k: None,
                sleep=lambda _: None,
            )


class MainTest(FakeServerTestCase):
    def test_invalid_model_name_exits_nonzero(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            ollama_models.main(["start", "nope"])
        self.assertNotEqual(0, raised.exception.code)

    def test_missing_subcommand_exits_nonzero(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            ollama_models.main([])
        self.assertNotEqual(0, raised.exception.code)

    def test_setup_without_ollama_and_without_install_fails(self) -> None:
        code = ollama_models.main(
            ["--host", self.host, "setup"], find=lambda: None, runner=self._no_run
        )
        self.assertEqual(1, code)

    def test_setup_pulls_only_missing_models(self) -> None:
        pulled = []

        def runner(command, **_kwargs):
            pulled.append(command)
            return type("Result", (), {"returncode": 0})()

        code = ollama_models.main(
            ["--host", self.host, "setup", "bge-m3", "nomic"],
            find=lambda: "ollama",
            runner=runner,
        )
        self.assertEqual(1, code)  # nomic still missing from the fake server
        self.assertEqual([["ollama", "pull", "nomic-embed-text"]], pulled)

    def test_start_warms_selected_model(self) -> None:
        code = ollama_models.main(
            ["--host", self.host, "start", "bge-m3"], find=lambda: "ollama"
        )
        self.assertEqual(0, code)
        self.assertEqual("bge-m3", self.server.embed_calls[0]["model"])

    def test_start_fails_when_model_not_installed(self) -> None:
        code = ollama_models.main(
            ["--host", self.host, "start", "nomic"], find=lambda: "ollama"
        )
        self.assertEqual(1, code)

    def test_stop_unloads_selected_model(self) -> None:
        code = ollama_models.main(["--host", self.host, "stop", "bge-m3"])
        self.assertEqual(0, code)
        self.assertEqual(0, self.server.embed_calls[0]["keep_alive"])

    def test_status_succeeds_when_server_up(self) -> None:
        self.assertEqual(0, ollama_models.main(["--host", self.host, "status"]))

    @staticmethod
    def _no_run(*_args: object, **_kwargs: object) -> None:
        raise AssertionError("no process should be run")


if __name__ == "__main__":
    unittest.main()
