# Blocks and items

The Forge 1.14 documentation describes blocks, block states, block interactions,
and items in separate pages. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
pages Blocks, Block States, Block Interaction, and Items (read 2026-12-29).

## Distinguish the objects

- A `Block` defines behavior in the world; its `BlockState` is a block together
  with values for its declared properties.
- An inventory stack is an `ItemStack` containing an `Item`. A `BlockItem`
  connects an item to a block and supplies the usual item-side placement
  behavior.
- Registering a block does not automatically register its `BlockItem`. Register
  one explicitly when players should hold or place the block. See
  [Registering content](registering-content.md).

## Choose state and behavior

- Use block properties for the finite state combinations needed to describe a
  block. The documentation says every combination is created at startup and
  block states are immutable; avoid adding properties that create unnecessary
  combinations.
- Use a separate block for a distinct named block type. Use a custom block class
  when the block needs behavior beyond its properties.
- Block interaction callbacks can run on both logical sides. Keep authoritative
  world changes on the logical server; see [Sides](sides.md).
- Use a tile entity for data that changes dynamically or needs per-block
  persistence, ticking, or dynamic rendering; see [Tile entities](tile-entities.md).