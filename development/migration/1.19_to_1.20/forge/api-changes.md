# API changes with source evidence

This page compares Forge `1.19.2-43.4.0` and `1.20.1-47.4.0`. These pinned
builds are examples, not proof that every build in either Minecraft release
line has identical APIs. See the [Forge 1.19 source reference](../../../../references/minecraftforge-source-1.19.md),
[Forge 1.20 source reference](../../../../references/minecraftforge-source-1.20.md),
the [Forge 1.20 documentation reference](../../../../references/forge-documentation-1.20.md),
the [1.19.2-to-1.19.3 primer](../../../../references/forge-porting-primer-1.19.2-to-1.19.3.md),
the [1.19.3-to-1.19.4 primer](../../../../references/forge-porting-primer-1.19.3-to-1.19.4.md),
and the [1.19.4-to-1.20 primer](../../../../references/forge-porting-primer-1.19.4-to-1.20.md).

## Creative tabs across 1.19.3 and 1.20.1

The migration from 1.19.2 crosses the 1.19.3 creative-tab redesign. The
1.19.2-to-1.19.3 primer describes moving tab ownership off item properties and
using `CreativeModeTabEvent` to register tabs or build their contents. In
Forge `1.20.1-47.4.0`, the target event is
`net.minecraftforge.event.BuildCreativeModeTabContentsEvent`; its source
declares it as a mod-bus event fired only on the logical client. Forge's 1.20
documentation uses this event for adding items to existing tabs and describes
custom tab registration through `CreativeModeTab` and a `DeferredRegister`.
Apply the 1.19.3 transition first, then update names and registration against
the exact target.

## Simple-channel message consumers

In Forge `1.19.2-43.4.0`, `SimpleChannel.MessageBuilder#consumer` is deprecated
for removal and directs callers to `consumerMainThread` or
`consumerNetworkThread`. In `1.20.1-47.4.0`, the old `consumer` method is
absent; both named methods are present. The source documents that
`consumerNetworkThread` runs on the network thread, while
`consumerMainThread` runs on the main thread. Select the handler based on
whether it accesses game state and verify packet handling and scheduling; do
not assume the old consumer's thread behavior is preserved.

## Capability constants

The 1.19.4-to-1.20 primer says the legacy `Capability*` holder classes were
removed. This is confirmed by the pinned artifacts: Forge `1.19.2-43.4.0`
contains `CapabilityEnergy`, `CapabilityFluidHandler`, and
`CapabilityItemHandler`, whose fields are deprecated for removal and forward
to `ForgeCapabilities`; Forge `1.20.1-47.4.0` no longer contains those holder
classes. Migrate references to the corresponding `ForgeCapabilities`
constants, and check the exact Forge target when porting to another build.

## Sapling growth event: primer/source discrepancy

The 1.19.4-to-1.20 primer maps
`net.minecraftforge.event.level.SaplingGrowTreeEvent` to
`BlockGrowFeatureEvent`. In Forge `1.20.1-47.4.0`,
`SaplingGrowTreeEvent` still exists, and `ForgeEventFactory.blockGrowFeature`
posts it. The target artifact's tree and fungus growth patches call that
helper; the artifact contains no `BlockGrowFeatureEvent`. The primer and
source findings are both recorded in their references. Keep this discrepancy
unresolved and check the exact Forge target's event declaration and dispatch
before renaming or replacing a handler.

## Item use and client drawing helpers

The Forge 1.19.2 source exposes `IForgeItem#onUsingTick`; that extension method
is absent from the pinned 1.20.1 `IForgeItem`. The 1.19.4-to-1.20 primer names
vanilla `Item#onUseTick` as the replacement. The Forge source artifact does
not include the vanilla `Item` source, so confirm the override and signature
in the target mappings.

In the pinned 1.20.1 source, `ScreenUtils` and its textured-rectangle and
gradient methods still exist but are deprecated for removal. Its declarations
point callers to `GuiGraphics#blit` and `GuiGraphics#fillGradient` (the
Forge documentation also describes the `GuiGraphics` extension methods).
Treat these as deprecated compatibility helpers, not as APIs already absent
from that artifact.

## Scope of the comparison

This is a selected Forge API comparison, not a complete Forge or vanilla
signature diff. The Forge source artifact does not contain vanilla Minecraft
classes. Apply the intermediate primers for 1.19.3 and 1.19.4, compare every
used override and helper with the mapped target source, and keep mapping-only
renames separate from removals and behavior changes.
