# MCP 2.0 (AI)

Context: AI. Back to the [index](index.md).

An informal name, confirmed by the maintainers, for the stateless generation of
[MCP (AI)](mcp.md): revision `2026-07-28` and later. Each request carries its
protocol version in `_meta["io.modelcontextprotocol/protocolVersion"]`, there is
no `initialize` handshake, and a client finds a server's versions with
`server/discover`.

- Source for the behavior:
  [MCP specification reference](../../references/mcp-specification.md). The
  name itself comes from the maintainers, not from a document, so there is no
  quote.
- Author: the Model Context Protocol project.
- Last updated: revision `2026-07-28`.
- Read on: 2026-12-29.
- Official name: no. The pages read did not call any revision "MCP 2.0". The
  "2.0" in the specification belongs to JSON-RPC 2.0. Do not put "2.0" in a
  request. Use the date revision.
- Related: [Legacy MCP (AI)](legacy-mcp.md).
- More: no documentation page yet. The
  [document search MCP server](../../tools/search/README.md) targets this
  revision.
