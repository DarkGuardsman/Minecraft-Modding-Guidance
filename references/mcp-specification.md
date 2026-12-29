# Model Context Protocol specification

## Source

- Name: Model Context Protocol (MCP) specification, revision `2026-07-28`, and
  its TypeScript schema.
- URLs:
  - <https://modelcontextprotocol.io/specification/latest>
  - <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio>
  - <https://modelcontextprotocol.io/specification/2026-07-28/server/discover>
  - <https://modelcontextprotocol.io/specification/latest/basic/lifecycle>
  - <https://raw.githubusercontent.com/modelcontextprotocol/specification/main/schema/2026-07-28/schema.ts>
- Version: revision `2026-07-28`, which the site served as `latest` on
  2026-12-29. The schema file declares `LATEST_PROTOCOL_VERSION` as
  `"2026-07-28"`.

## How it was referenced

Read online. Facts taken from it:

- MCP uses JSON-RPC 2.0 messages. Revisions are named by date. The page did not
  show a revision called "MCP 2.0"; the "2.0" belongs to JSON-RPC.
- Revision `2026-07-28` and later are "modern": every request carries its
  protocol version and client capabilities in
  `_meta["io.modelcontextprotocol/protocolVersion"]` and related keys, and there
  is no `initialize` handshake. Revisions `2025-11-25` and earlier are "legacy"
  and use `initialize`.
- Servers must implement `server/discover`. Its result has `supportedVersions`,
  `capabilities`, optional `instructions`, and the server name and version under
  `_meta["io.modelcontextprotocol/serverInfo"]`.
- A server that does not support the requested version must reply with an
  `UnsupportedProtocolVersionError`. The schema gives it code `-32022` and
  `data` holding `supported` (a list) and `requested`.
- The standard JSON-RPC codes in the schema are `-32700` (parse), `-32600`
  (invalid request), `-32601` (method not found), `-32602` (invalid params) and
  `-32603` (internal).
- Over stdio the server reads one JSON-RPC message per line from `stdin` and
  writes one per line to `stdout`. Messages must not contain embedded newlines.
  The server must not write anything else to `stdout` and may log to `stderr`.
  The client shuts the server down by closing its input.
- A server that supports both eras may serve a request carrying modern `_meta`
  statelessly and treat an `initialize` request as a legacy session.
- Every result has `resultType`; `"complete"` is the normal value. Listing and
  read results also carry `ttlMs` and `cacheScope` (`"public"` or `"private"`).
- `tools/list` returns `tools`, each with `name`, optional `title` and
  `description`, an `inputSchema` of `type: "object"`, and optional
  `annotations` such as `readOnlyHint`. `tools/call` takes `name` and
  `arguments`, and returns `content` (blocks such as `{"type": "text"}`),
  optional `structuredContent`, and `isError` for tool failures.
- `resources/list` returns `resources` with `uri`, `name` and `mimeType`.
  `resources/read` takes a `uri` and returns `contents` holding `uri`,
  `mimeType` and `text`. Server capabilities name features as `tools` and
  `resources`.

## When it was referenced

- 2026-12-29

## What it was used for

- [Document search models and MCP server](../tools/search/README.md)

## Corrections

None known. The site pages were summarized by the fetch tool in places, so the
schema file was read directly for the field names and error codes above.
