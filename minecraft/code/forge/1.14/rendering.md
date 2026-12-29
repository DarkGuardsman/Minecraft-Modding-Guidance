# Rendering

Forge 1.14 documents dynamic tile-entity rendering, custom item-stack rendering,
and tint handlers. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
pages Tile Entity Renderer, ItemStackTileEntityRenderer, and Coloring Textures
(read 2026-12-29).

- Use a tile-entity renderer when a block's appearance cannot be represented by
  a static baked model. The block must have a tile entity.
- A renderer instance is shared for its tile-entity type. Keep data belonging
  to one placed block in that block's tile entity, not in renderer fields.
- The documentation describes a fast renderer that batches vertices but does
  not allow direct OpenGL calls. Check the target Forge source for its API.
- An item can supply an item-stack tile-entity renderer for a model that opts
  into built-in rendering. This is separate from ordinary item model JSON.
- Tint indices in models connect faces or item layers to registered block or
  item color handlers. Register those handlers on the client.

See [Tile entities](tile-entities.md) for persistence and synchronization, and
[Sides](sides.md) for dedicated-server safety. The 1.14 rendering pages contain
older API names in examples; verify method signatures against the source before
copying code.