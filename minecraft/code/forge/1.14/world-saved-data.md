# World saved data

Forge 1.14's `WorldSavedData` mechanism stores data associated with a world,
either shared across dimensions or separately per dimension. Source:
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page World Saved Data (read 2026-12-29).

- Extend `WorldSavedData` and implement its NBT read and write behavior for the
  mod's fields.
- Call `markDirty()` after changing data. The documentation says saving does
  not call the write method for data that has not been marked dirty.
- Choose shared map storage or per-world storage based on whether values should
  be common across dimensions.
- Server and client worlds have separate data instances. Synchronize data
  explicitly if client code needs it; world-saved data is not a network sync
  mechanism.

See [Tile entities](tile-entities.md) for data owned by a block and
[Networking](networking.md) for sending data to clients.