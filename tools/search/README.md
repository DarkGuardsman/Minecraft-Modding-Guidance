# Document search

Tools for searching Markdown and keeping retrieved context small:

- A script that sets up and starts two local embedding models,
  `nomic-embed-text` and `bge-m3`, through
  [Ollama](../../references/ollama-documentation.md).
- A small [MCP](../../references/mcp-specification.md) server that lets an agent
  list, search, and read the Markdown files in a folder, using those models when
  they are running.

Both use only the Python standard library. There is no vector database; the
server keeps its index in memory and can save embeddings to a cache file.

## Files

- [ollama_models.py](ollama_models.py): the `setup`, `start`, `stop`, and
  `status` commands for the models.
- [mcp_server.py](mcp_server.py): the MCP server (stdio).
- [docsearch.py](docsearch.py): Markdown chunking, safe document access,
  keyword and embedding search. The server is a thin layer over it.
- `test_*.py`: `unittest` tests that use fake Ollama servers and temporary
  folders.

Run all tests with `python -m unittest` from this folder.

## Model commands

Run from this folder. Each command takes `nomic`, `bge-m3`, or `all`; with no
name it uses both models.

- `python ollama_models.py setup --install`: installs Ollama if missing
  (winget on Windows, Homebrew on macOS), then pulls the models.
- `python ollama_models.py setup`: pulls missing models; fails with the download
  link if Ollama is missing.
- `python ollama_models.py start [model]`: starts `ollama serve` in the
  background if it is not running, then loads the models.
- `python ollama_models.py start --no-warm`: only makes sure the server is
  running.
- `python ollama_models.py stop [model]`: unloads models from memory; the server
  keeps running.
- `python ollama_models.py status`: reports whether the server is up and which
  models are installed.

Every command is safe to repeat. `start` does nothing if the server is already
running, so a caller can run it before each search. Exit status is `0` on
success and `1` on failure. `--host` or the `OLLAMA_HOST` variable selects a
different server address.

## MCP server

`python mcp_server.py --root <folder>` serves the Markdown files under the
folder. An MCP client launches it as a subprocess and talks to it over standard
input and output.

Options:

- `--root`: folder to serve. Defaults to the current folder.
- `--model`: `nomic` (default), `bge-m3`, or `none` for keyword search
  only.
- `--host`: Ollama address. Defaults to `OLLAMA_HOST`, then
  `127.0.0.1:11434`.
- `--cache`: JSON file that stores embeddings so a restart does not re-embed
  unchanged files.
- `--autostart`: start the Ollama server on the first search if it is not
  running and `ollama` is on PATH.

Tools, all read-only:

- `search_documents` (`query`, optional `limit`, 1 to 20, default 5): returns the
  best sections, each with its path, heading, score, and text.
- `get_document` (`path`, optional `heading`): returns a whole file, or only the
  sections whose heading contains the text. Prefer `heading` to keep context
  small.
- `list_documents` (optional `folder`): lists relative paths.

Resources: each document is listed by `resources/list` with a `doc:///{path}`
URI and read with `resources/read`.

How search works:

- Files are split at Markdown headings into chunks of at most 2000 characters,
  and a chunk's heading path (for example `Guide > Build`) is part of what is
  searched. Code blocks are never split, and `#` lines inside them are not
  treated as headings.
- Keyword ranking (BM25) and embedding similarity are combined by reciprocal
  rank fusion. If the model is `none`, Ollama is not running, or an embedding
  request fails, the server answers with keyword ranking alone and reports
  `"mode": "keyword"` in the result instead of failing.
- The index checks file sizes and modification times on every search, so edits,
  new files, and deleted files are picked up without a restart. The first
  hybrid search embeds every chunk, which takes longer for a large folder; use
  `--cache` so later runs skip unchanged chunks.
- Only `.md` files under `--root` can be read. Paths that leave the folder, and
  files in `.git`, `node_modules`, `.scratch`, `build`, `target`, `.venv`, and
  `__pycache__`, are refused.

Example client entry. The `mcpServers` layout below is how several clients
configure stdio servers; check your client's documentation for the exact file
and keys.

```json
{
  "mcpServers": {
    "guidance-search": {
      "command": "python",
      "args": [
        "C:/path/to/Minecraft-Modding-Guidance/tools/search/mcp_server.py",
        "--root",
        "C:/path/to/Minecraft-Modding-Guidance",
        "--cache",
        "C:/path/to/Minecraft-Modding-Guidance/.scratch/embeddings.json",
        "--autostart"
      ]
    }
  }
}
```

Protocol support: the server speaks revision `2026-07-28` (per-request
`_meta`, `server/discover`). It also answers the older `initialize` handshake
with revision `2025-11-25`, so a client that has not moved to per-request
metadata can still connect. Other notification messages are ignored. It sends
no server-initiated messages.

## Facts from Ollama

Sources: [Ollama documentation](../../references/ollama-documentation.md).

- The server listens on `127.0.0.1:11434` by default.
- `nomic-embed-text` is a 274 MB download with a 2K context window in Ollama's
  build. `bge-m3` is 1.2 GB with an 8K context window. The server sends
  the `search_document:` and `search_query:` prefixes (each followed by a space)
  to `nomic-embed-text` only.
  That prefix convention comes from the earlier model recommendation and was
  not re-checked against the model card.
- Models unload after 5 minutes by default. `start` loads a model with a
  `keep_alive` of `30m` (change it with `--keep-alive`) so searches do not wait
  for a reload.

## Status

- Verified: the argument handling, the server and model logic, the chunking,
  search, caching, path checks, and the MCP message handling, using the tests
  against fake Ollama servers and temporary folders.
- Verified: on 2026-12-29 the real `mcp_server.py` process, started with
  `--model none` against this repository, answered `server/discover`,
  `search_documents`, and `resources/list` over standard input and output, and
  refused a path outside `--root`.
- Verified: `winget search Ollama` on 2026-12-29 listed the package id
  `Ollama.Ollama`, which `setup --install` uses on Windows.
- Unverified: a run against a real Ollama install, so hybrid search quality with
  the real models is untested. Confirm with
  `python ollama_models.py setup --install` then `python ollama_models.py start`.
- Unverified: that `/api/embed` accepts `keep_alive`. The Ollama FAQ documents
  it only for `/api/generate` and `/api/chat`. If `start` shows the model
  unloading after 5 minutes, set `OLLAMA_KEEP_ALIVE` on the server instead.
- Unverified: a connection from a real MCP client. The messages follow the
  schema, but no client was used to test them.
- Not covered: stopping the Ollama server itself, a reranker, per-file
  summaries, and the Streamable HTTP transport.
