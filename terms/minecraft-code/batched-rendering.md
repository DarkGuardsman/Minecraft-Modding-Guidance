# Batched rendering (Minecraft code)

Context: Minecraft code. Back to the [index](index.md).

In Forge 1.15 rendering, batching means submitting geometry through buffers
associated with render types so that groups of geometry can be drawn together.
Source: the batching section in the [Forge 1.14 to 1.15 porting-primer
reference](../../references/forge-porting-primer-1.14-to-1.15.md).

> The game does that at the end of the frame, batching everything of one render
> type together.

- Source: [Forge 1.14 to 1.15 porting-primer reference](../../references/forge-porting-primer-1.14-to-1.15.md),
  section Batching.
- Author: williewillus.
- Last updated: 2025-08-24, the Gist revision date.
- Read on: 2026-12-31.
- Official name: no; the primer labels this section “Batching.”
- More: [Forge migration: code and runtime](../../development/migration/1.14_to_1.15/forge/code-and-runtime.md).
