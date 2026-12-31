# API changes with source evidence

This page compares Forge `1.17.1-37.1.1` and `1.18.2-40.2.21`. These pinned
builds are examples, not proof that every Forge build in either Minecraft
release line has identical APIs. See the [1.17 Forge source reference](../../../../references/minecraftforge-source-1.17.md),
[1.18 Forge source reference](../../../../references/minecraftforge-source-1.18.md),
the [Forge 1.17 documentation reference](../../../../references/forge-documentation-1.17.md),
and the [Forge 1.18 documentation reference](../../../../references/forge-documentation-1.18.md).

## Block-entity serialization

The Forge 1.17 documentation describes overriding
`BlockEntity#save(CompoundTag)` and `BlockEntity#load(CompoundTag)` to persist
block-entity data. The 1.18 documentation instead describes
`BlockEntity#saveAdditional(CompoundTag)` and `BlockEntity#load(CompoundTag)`.
For the target, move custom writes to `saveAdditional` and retain the intended
read behavior in `load`; call the superclass methods and preserve the target's
reserved tag fields. Both documentation versions require marking changed data
with `setChanged`.

## Menu factory type

Forge `1.17.1-37.1.1` declares `IForgeContainerType<T>` in
`net.minecraftforge.common.extensions` and imports
`net.minecraftforge.fmllegacy.network.IContainerFactory`. Forge
`1.18.2-40.2.21` declares `IForgeMenuType<T>` in the same extensions package
and imports `net.minecraftforge.network.IContainerFactory`. Both expose a
static `create(IContainerFactory<T>)` factory and a `create(int, Inventory,
FriendlyByteBuf)` method. Update the interface and factory import, then verify
the registered menu and client-side extra data handling.

## World-render events

The 1.17 source artifact provides `RenderWorldLastEvent`, with getters named
`getContext`, `getMatrixStack`, and `getPartialTicks`. The 1.18.2 source
artifact no longer contains that class. It provides
`RenderLevelStageEvent#getStage()` and stage-specific render context; its
`RenderLevelLastEvent` has different getter names and is deprecated for
removal since 1.18.2. The target source recommends choosing an appropriate
`RenderLevelStageEvent.Stage`; no single stage directly replaces the old last
event. The 1.18 documentation's event example still names
`RenderLevelLastEvent`, so follow the pinned target source for this event and
confirm the appropriate stage for the mod's rendering.

## Tooltip events

`RenderTooltipEvent` exists in both source artifacts, but its API differs. In
1.17, the base event exposes `getMatrixStack()` and `getLines()`; in 1.18.2,
the pose accessor is `getPoseStack()` and the base event exposes components.
The `Pre` constructor signatures also differ. `GatherComponents` exists in
both versions, so it is not a newly added 1.18 event. Compare each handler and
its data needs against the target declaration rather than applying a rename
without checking the event phase.

## Scope of the comparison

These examples are not a complete import or signature table. Compare every
Forge event, helper, renderer, override, and networking path used by the mod
against the exact target source. Keep mapping-only name changes separate from
removed or behaviorally changed APIs.
