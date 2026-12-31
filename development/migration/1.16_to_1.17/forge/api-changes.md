# API changes with source evidence

This page compares Forge `1.16.5-36.2.39` and `1.17.1-37.1.1` source
artifacts. These are pinned comparison builds, not proof that all Forge builds
in either Minecraft version line have identical APIs. Source details are in
the [Forge 1.16 source reference](../../../../references/minecraftforge-source-1.16.md),
[Forge 1.17 source reference](../../../../references/minecraftforge-source-1.17.md),
and [1.17 documentation reference](../../../../references/forge-documentation-1.17.md).

## Capability registration and lookup

In Forge `1.16.5-36.2.39`, `CapabilityManager.register(Class<T>,
Capability.IStorage<T>, Callable<? extends T>)` accepts a storage handler and
default-instance factory. In Forge `1.17.1-37.1.1`, capability registration is
exposed through `RegisterCapabilitiesEvent.register(Class<T>)`, an event on the
mod event bus. The target source also adds
`CapabilityManager.get(CapabilityToken<T>)`; `CapabilityToken<T>` captures the
generic type through an anonymous subclass, and `Capability` exposes
`isRegistered()` and `addListener(...)`.

The target `Capability` source no longer declares `Capability.IStorage`. The
primer describes the old storage object as removed without a direct replacement.
Audit registration, lookup, provider, and NBT serialization code separately;
move persistence behavior into the provider's serialization path as required
and test old saved data. Do not treat `CapabilityToken` as a replacement for a
provider or serializer.

## Tool types, actions, and tiers

The 1.16.5 source contains `net.minecraftforge.common.ToolType`; the 1.17.1
source artifact does not. The 1.17 source provides `ToolAction`, `ToolActions`,
`ForgeTier`, and `TierSortingRegistry.registerTier(...)`. The primer describes
the 1.17 tool redesign as tag-based: audit `ToolType`, harvest-tool and
harvest-level settings, custom tier ordering, and tool-specific behavior.

There is not a one-for-one replacement from a tool type to a tool action.
Represent block mining requirements with the target's data tags and tier
system, and use tool actions for behaviors a tool advertises or a block queries.
Check target Forge source and documentation for the exact tag formats and
registration order used by the selected build.

## Block hooks and mapping-sensitive signatures

One source-checked `IForgeBlock` example changes from
`getSlipperiness(BlockState, IWorldReader, BlockPos, Entity)` in 1.16.5 to
`getFriction(BlockState, LevelReader, BlockPos, Entity)` in 1.17.1. Both the
method name and Minecraft types differ. This is one example, not a complete
method-rename list; compare every override, call, and import with the selected
mapped source.

The primer also reports that Forge's position-aware `isAir` hook is removed in
1.17. Find overrides and callers that depend on it, then check the target's
block-state API and preserve the intended behavior. Do not substitute a method
solely because its name is similar.

## Block entities and client overlays

The primer reports that `TileEntity` becomes `BlockEntity` and
`TileEntityProvider` is replaced by `EntityBlock`. Forge's 1.17 documentation describes
the target `EntityBlock` creation and ticker methods. Update registrations,
block implementations, renderers, and saved-data code against the exact target
signatures; these names alone do not define a save-conversion policy.

The 1.17.1 source artifact contains `OverlayRegistry`, with synchronized
registration methods for placing an overlay at the top or bottom, or above or
below another overlay. Its source documentation says to call registration from
`FMLClientSetupEvent`. If the mod draws a HUD overlay, use the target overlay
API and verify ordering and enable/disable behavior in-game.

## Imports, events, and remaining signatures

The examples above are not an exhaustive vanilla or Forge import table. A
changed import may be a mapping rename, package move, API replacement, or
behavior change. Record the source and target declaration for each affected
use, including its event bus, logical side, parameters, return type, and
registration timing. Check project-used events and integrations against the
selected target; the primer notes that `OnDatapackSyncEvent` is also available
in Forge 1.16.5, so it is not necessarily new to every 1.17 migration.
