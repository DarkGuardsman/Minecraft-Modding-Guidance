"""Set up and start local Ollama embedding models for Markdown search.

Subcommands: ``setup`` (install Ollama on request, pull models), ``start``
(ensure the server runs and load models into memory), ``stop`` (unload models)
and ``status``. Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Callable, Optional, Sequence
from urllib.parse import urlsplit

MODELS = {"nomic": "nomic-embed-text", "bge-m3": "bge-m3"}
DEFAULT_PORT = 11434
DEFAULT_KEEP_ALIVE = "30m"
SERVER_TIMEOUT_SECONDS = 30
PROBE_TIMEOUT_SECONDS = 2
REQUEST_TIMEOUT_SECONDS = 10
LOAD_TIMEOUT_SECONDS = 300
POLL_INTERVAL_SECONDS = 0.5
WINDOWS_INSTALL = [
    "winget",
    "install",
    "--id",
    "Ollama.Ollama",
    "-e",
    "--accept-package-agreements",
    "--accept-source-agreements",
]
MACOS_INSTALL = ["brew", "install", "ollama"]
DOWNLOAD_URL = "https://ollama.com/download"


class OllamaError(Exception):
    """Raised when the Ollama server cannot be reached or misbehaves."""


def resolve_models(names: Sequence[str]) -> list[str]:
    """Map aliases (``nomic``, ``bge-m3``, ``all``) to Ollama model tags."""
    if not names or "all" in names:
        return list(MODELS.values())
    unknown = [name for name in names if name not in MODELS]
    if unknown:
        raise ValueError(
            f"unknown model {unknown[0]!r}; choose from {', '.join(MODELS)} or all"
        )
    return [MODELS[name] for name in names]


def normalize_host(value: str) -> str:
    """Turn an ``OLLAMA_HOST`` style value into a client base URL."""
    text = value.strip() or f"127.0.0.1:{DEFAULT_PORT}"
    if "://" not in text:
        text = f"http://{text}"
    parts = urlsplit(text)
    hostname = parts.hostname or "127.0.0.1"
    if hostname == "0.0.0.0":
        hostname = "127.0.0.1"
    return f"{parts.scheme}://{hostname}:{parts.port or DEFAULT_PORT}"


def request_json(
    host: str,
    path: str,
    payload: Optional[dict] = None,
    timeout: float = REQUEST_TIMEOUT_SECONDS,
) -> dict:
    """GET (no payload) or POST (JSON payload) to the server and decode JSON."""
    data = None if payload is None else json.dumps(payload).encode()
    request = urllib.request.Request(
        host + path, data=data, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read())
    except (OSError, ValueError) as error:
        raise OllamaError(f"{host}{path}: {error}") from error


def server_is_up(host: str) -> bool:
    """Return True when the server answers its version endpoint."""
    try:
        request_json(host, "/api/version", timeout=PROBE_TIMEOUT_SECONDS)
    except OllamaError:
        return False
    return True


def installed_models(host: str) -> set[str]:
    """Names of pulled models, with the implicit ``:latest`` tag removed."""
    names = (m["name"] for m in request_json(host, "/api/tags").get("models", []))
    return {name.removesuffix(":latest") for name in names}


def find_ollama() -> Optional[str]:
    """Locate the ``ollama`` executable on PATH or in its Windows default."""
    found = shutil.which("ollama")
    if found:
        return found
    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        candidate = Path(local_app_data) / "Programs" / "Ollama" / "ollama.exe"
        if candidate.is_file():
            return str(candidate)
    return None


def install_command(platform: str) -> Optional[list[str]]:
    """Package-manager command that installs Ollama, or None if unsupported."""
    if platform == "win32":
        return WINDOWS_INSTALL
    if platform == "darwin":
        return MACOS_INSTALL
    return None


def ensure_server(
    host: str,
    ollama_path: str,
    timeout: float = SERVER_TIMEOUT_SECONDS,
    popen: Callable = subprocess.Popen,
    sleep: Callable[[float], None] = time.sleep,
    clock: Callable[[], float] = time.monotonic,
) -> bool:
    """Start ``ollama serve`` in the background if needed; True if launched."""
    if server_is_up(host):
        return False
    detach = {}
    if sys.platform == "win32":
        detach["creationflags"] = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(
            subprocess, "CREATE_NEW_PROCESS_GROUP", 0
        )
    else:
        detach["start_new_session"] = True
    popen(
        [ollama_path, "serve"],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        **detach,
    )
    deadline = clock() + timeout
    while clock() < deadline:
        if server_is_up(host):
            return True
        sleep(POLL_INTERVAL_SECONDS)
    if server_is_up(host):
        return True
    raise OllamaError(f"server did not answer at {host} within {timeout} seconds")


def warm(host: str, tag: str, keep_alive: str) -> int:
    """Load a model into memory and keep it there; return embedding size."""
    reply = request_json(
        host,
        "/api/embed",
        {"model": tag, "input": "warm up", "keep_alive": keep_alive},
        timeout=LOAD_TIMEOUT_SECONDS,
    )
    return len(reply["embeddings"][0])


def unload(host: str, tag: str) -> None:
    """Ask the server to release a model from memory immediately."""
    request_json(
        host,
        "/api/embed",
        {"model": tag, "input": "", "keep_alive": 0},
        timeout=LOAD_TIMEOUT_SECONDS,
    )


def _error(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def _install_ollama(runner: Callable, find: Callable[[], Optional[str]]) -> Optional[str]:
    command = install_command(sys.platform)
    if command is None:
        _error(f"no automatic install for this system; see {DOWNLOAD_URL}")
        return None
    print(f"installing Ollama: {' '.join(command)}")
    if runner(command, check=False).returncode != 0:
        _error("the install command failed")
        return None
    path = find()
    if path is None:
        _error("Ollama installed but not found; open a new terminal and retry")
    return path


def run_setup(args: argparse.Namespace, find: Callable, runner: Callable) -> int:
    """Install Ollama when asked, start it, and pull the missing models."""
    path = find()
    if path is None:
        if not args.install:
            return _error(
                f"Ollama not found. Rerun with --install or see {DOWNLOAD_URL}"
            )
        path = _install_ollama(runner, find)
        if path is None:
            return 1
    ensure_server(args.host, path)
    present = installed_models(args.host)
    for tag in args.tags:
        if tag in present:
            print(f"{tag}: already installed")
            continue
        print(f"{tag}: pulling")
        if runner([path, "pull", tag], check=False).returncode != 0:
            print(f"{tag}: pull failed", file=sys.stderr)
    missing = [tag for tag in args.tags if tag not in installed_models(args.host)]
    if missing:
        return _error(f"models still missing: {', '.join(missing)}")
    print("setup complete")
    return 0


def run_start(args: argparse.Namespace, find: Callable) -> int:
    """Make sure the server runs and the selected models are loaded."""
    path = find()
    if path is None:
        return _error("Ollama not found. Run the setup command first")
    if ensure_server(args.host, path):
        print(f"started Ollama server at {args.host}")
    missing = [tag for tag in args.tags if tag not in installed_models(args.host)]
    if missing:
        return _error(f"not installed: {', '.join(missing)}. Run setup first")
    if args.no_warm:
        return 0
    for tag in args.tags:
        print(f"{tag}: ready, {warm(args.host, tag, args.keep_alive)} dimensions")
    return 0


def run_stop(args: argparse.Namespace) -> int:
    """Unload the selected models; the server itself is left running."""
    if not server_is_up(args.host):
        print("server not running; nothing to unload")
        return 0
    for tag in args.tags:
        unload(args.host, tag)
        print(f"{tag}: unloaded")
    return 0


def run_status(args: argparse.Namespace) -> int:
    """Report whether the server is up and which models are installed."""
    if not server_is_up(args.host):
        return _error(f"server not running at {args.host}")
    present = installed_models(args.host)
    print(f"server running at {args.host}")
    for tag in args.tags:
        print(f"{tag}: {'installed' if tag in present else 'missing'}")
    return 0


def model_names(value: str) -> str:
    """Argparse type that rejects names outside the supported aliases."""
    if value != "all" and value not in MODELS:
        raise argparse.ArgumentTypeError(
            f"unknown model {value!r}; choose from {', '.join(MODELS)} or all"
        )
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--host",
        default=os.environ.get("OLLAMA_HOST", ""),
        help="server address; defaults to OLLAMA_HOST or 127.0.0.1:11434",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    for name, text in (
        ("setup", "install Ollama (with --install) and pull the models"),
        ("start", "start the server and load the models"),
        ("stop", "unload the models from memory"),
        ("status", "show server and model state"),
    ):
        sub = commands.add_parser(name, help=text, description=text)
        sub.add_argument(
            "models",
            nargs="*",
            type=model_names,
            help=f"{', '.join(MODELS)}, or all (default)",
        )
        if name == "setup":
            sub.add_argument(
                "--install", action="store_true", help="install Ollama if missing"
            )
        if name == "start":
            sub.add_argument("--keep-alive", default=DEFAULT_KEEP_ALIVE)
            sub.add_argument(
                "--no-warm", action="store_true", help="only start the server"
            )
    return parser


def main(
    argv: Optional[Sequence[str]] = None,
    *,
    find: Callable[[], Optional[str]] = find_ollama,
    runner: Callable = subprocess.run,
) -> int:
    """Entry point; returns the process exit status."""
    args = build_parser().parse_args(argv)
    args.host = normalize_host(args.host)
    args.tags = resolve_models(args.models)
    try:
        if args.command == "setup":
            return run_setup(args, find, runner)
        if args.command == "start":
            return run_start(args, find)
        if args.command == "stop":
            return run_stop(args)
        return run_status(args)
    except OllamaError as error:
        return _error(str(error))


if __name__ == "__main__":
    sys.exit(main())
