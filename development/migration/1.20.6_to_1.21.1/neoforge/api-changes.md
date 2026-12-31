# API changes

This page summarizes selected changes in the vanilla 1.21 update and the
NeoForge 21.0 series that can affect a port to NeoForge 21.1. The vanilla
primers are high-level and non-exhaustive; the NeoForge announcement describes
changes at different 21.0 patch levels. Check the exact target sources before
applying any change.

## Vanilla changes in 1.21

- `ResourceLocation` constructors are private. Replace direct construction
  with the factory appropriate to the input, such as
  `ResourceLocation.fromNamespaceAndPath`, `ResourceLocation.parse`, or
  `ResourceLocation.withDefaultNamespace`. The primer also documents the
  `of` to `bySeparator` rename and removal of `isValidResourceLocation`.
- Datapack directory names that were plural became singular in several
  categories. Examples include `tags/blocks` to `tags/block`, `recipes` to
  `recipe`, `loot_tables` to `loot_table`, and `advancements` to
  `advancement`; see the full path list in the primer and update source and
  generated resources.
- Enchantments became datapack registry objects. Methods that accepted an
  `Enchantment` now use `Holder<Enchantment>` in affected APIs, fields in
  `Enchantments` are `ResourceKey<Enchantment>`, and effect checks use
  `EnchantmentEffectComponents`. Review code, tags, and data-driven
  enchantment definitions together.

## NeoForge changes

- The NeoForge 21.0 announcement says `ModLoadingContext#registerConfig` was
  replaced by `ModContainer#registerConfig`. Prefer the mod's injected
  `ModContainer` rather than retrieving global loading context.
- `FMLJavaModLoadingContext#get` was removed. The announcement names
  `ModLoadingContext#get` as a direct replacement but discourages it; prefer
  the mod event bus passed to the mod constructor where possible.
- `DistExecutor` was removed. Keep client-only references isolated from
  common/server classes and use the target's supported side or entrypoint
  pattern.
- `ItemHandlerHelper#copyStackWithSize` and
  `ItemHandlerHelper#canItemStacksStack` were replaced by
  `ItemStack#copyWithCount` and `ItemStack#isSameItemSameComponents` in the
  21.0 announcement.
- The announcement records additional changes by patch level, including the
  enum-extension rework, damage-pipeline events, replacement of `PlantType`,
  and the rename from `ToolActions` to `ItemAbilities`. If the mod uses these
  systems, verify the target version and current API before porting them.

## Limits

These are selected examples, not a complete NeoForge or Minecraft method
signature diff. Apply all relevant intermediary primers, search the target
sources for each old symbol, and test event, threading, and side behavior.
