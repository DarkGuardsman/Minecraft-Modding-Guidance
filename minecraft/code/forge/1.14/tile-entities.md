# Tile entities

In Forge 1.14, a tile entity is block-bound data and behavior used for cases such
as inventories, ticking machines, and dynamic rendering. Source:
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
pages Tile Entities and Tile Entity Renderer (read 2026-12-29).

## Registration and persistence

- A tile entity class is registered through a `TileEntityType` that supplies a
  factory and the blocks allowed to use that type.
- The block provides the tile entity through its tile-entity methods. See
  [Registering content](registering-content.md) for registry timing.
- Save custom fields in the tile entity's NBT read/write methods and call the
  superclass methods. The documentation identifies `id`, coordinates,
  `ForgeData`, and `ForgeCaps` as reserved keys.
- Call `markDirty()` after changing persistent state so the containing chunk
  will save the change.

## Ticking and client updates

- A ticking tile entity runs its tick method each game tick. Avoid expensive
  work there or run it less often when appropriate.
- Server data is not automatically synchronized to clients. The documentation
  describes update tags on chunk load, block-update packets, and custom network
  messages as separate synchronization choices.
- Send only data the client needs. For delayed messages, check that the target
  chunk is loaded and the tile entity still exists before applying the update.

See [Rendering](rendering.md) for tile-entity renderers and
[Networking](networking.md) for `SimpleChannel` messages.