# Ollama documentation

## Source

- Name: Ollama Local FAQ and the Ollama model library pages for
  `nomic-embed-text` and `bge-m3`.
- URLs:
  - <https://raw.githubusercontent.com/ollama/ollama/main/docs/faq.mdx>
  - <https://ollama.com/library/nomic-embed-text>
  - <https://ollama.com/library/bge-m3>
- Version: `main` branch of `ollama/ollama` and the library pages as served on
  2026-12-29. No release number was shown.

## How it was referenced

Read online. Facts taken from it:

- The server binds `127.0.0.1` port `11434` by default, and the `OLLAMA_HOST`
  environment variable changes the bind address.
- Models stay in memory for 5 minutes by default. The `keep_alive` parameter is
  documented for the `/api/generate` and `/api/chat` endpoints, where `0`
  unloads a model and `-1` keeps it loaded. `OLLAMA_KEEP_ALIVE` sets the server
  default. The FAQ does not mention `keep_alive` for `/api/embed`.
- `nomic-embed-text:latest` is listed at 274 MB with a 2K context window.
- `bge-m3:latest` is listed at 1.2 GB with an 8K context window, and its readme
  gives up to 8192 tokens of input.
- Both library pages show `ollama pull <model>` and a `POST /api/embed` request
  with `model` and `input`.

## When it was referenced

- 2026-12-29

## What it was used for

- [Document search models](../tools/search/README.md)

## Corrections

None known.
