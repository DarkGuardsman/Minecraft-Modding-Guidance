# Entity data synchronization

Forge 1.14 documents separate approaches for data sent when an entity spawns and
data that changes later. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Networking, Entities (read 2026-12-29).

- Implement `IEntityAdditionalSpawnData` for extra values needed by the client
  at spawn time that do not change afterward. Its read and write methods
  serialize those values to and from the spawn buffer.
- Use the vanilla entity data-parameter system for values that change during
  play and need automatic server-to-client synchronization.
- Declare data parameters only for entity classes the mod owns. The
  documentation warns that adding parameters to another mod's entity can
  desynchronize network IDs.
- Register the parameters in the entity's data-registration method, call the
  superclass implementation, and use the entity data manager to read or update
  the values.

This synchronization is distinct from arbitrary packets sent through
[SimpleImpl](networking.md).