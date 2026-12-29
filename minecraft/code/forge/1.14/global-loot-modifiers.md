# Global loot modifiers

Forge 1.14 provides global loot modifiers for data-driven changes to generated
loot. Sources: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Global Loot Modifiers, and [MinecraftForge source 1.14.x](../../../../references/minecraftforge-source-1.14.md),
`LootModifierManager`, `GlobalLootModifierSerializer`, and `ForgeHooks` (read
2026-12-29).

## Data files

- `data/forge/loot_modifiers/global_loot_modifiers.json` lists modifier IDs in
  order. Its `replace` setting controls whether the current list is cleared
  before entries are applied.
- Each modifier's JSON contains a serializer `type`, conditions, and any
  modifier-specific fields. The file is part of the mod's `data` resources.
- The checked 1.14 source loads the layered list at
  `forge:loot_modifiers/global_loot_modifiers.json` and uses the order in that
  list when applying modifiers.

## Implementation

- Implement the modifier behavior using `LootModifier` or
  `IGlobalLootModifier`, and provide a `GlobalLootModifierSerializer` that reads
  its JSON fields.
- Register the serializer in Forge's loot-modifier-serializer registry.
- Keep configurable values in JSON where data-pack authors need to tune the
  behavior. Verify inputs before changing generated drops.

The documentation's example links to a test under the Forge `1.15.x` branch; it
is not treated here as a verified 1.14 example. This source discrepancy is noted
in the [Forge documentation reference](../../../../references/forge-documentation-1.14.md).