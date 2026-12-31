# API changes with source evidence

This page records specific comparisons between Forge source branch `1.15.x`
at commit `5e392f60120fc0330133ec78835454858e4b7732` (Minecraft 1.15.2) and
branch `1.16.x` at commit `b3426008d3c3a256fcfaf9d780682c45ab1d1fdb` (Minecraft
1.16.5). These are source comparison points, not proof that every build in
either version range has identical APIs. Source details are recorded in the
[1.15 Forge source reference](../../../../references/minecraftforge-source-1.15.md)
and [1.16 Forge source reference](../../../../references/minecraftforge-source-1.16.md).

## Forge lifecycle and queued work

In the checked 1.15 source, `FMLCommonSetupEvent` extends
`ModLifecycleEvent`; its documentation points to the static
`DeferredWorkQueue` for work that must run after parallel event dispatch. The
`DeferredWorkQueue` class is already marked deprecated in that source.

In the checked 1.16 source, `FMLCommonSetupEvent` extends
`ParallelDispatchEvent`. That base class adds
`CompletableFuture<Void> enqueueWork(Runnable)` and
`<T> CompletableFuture<T> enqueueWork(Supplier<T>)`. Prefer the event's
`enqueueWork` for work scheduled from a parallel lifecycle event. The 1.16
source retains deprecated `DeferredWorkQueue.runLater(Runnable)`; it was not
removed in this comparison. Check which event class is being handled before
using `enqueueWork`.

## Biome and reload events

The checked 1.16 source adds Forge's `BiomeLoadingEvent` in the
`net.minecraftforge.event.world` package; the 1.15 source has no class at that
path. Its `getGeneration()` and
`getSpawns()` accessors return Forge builder objects for biome generation and
mob spawns. `getName()` returns a nullable `ResourceLocation`, so code must
handle a null name. The event is part of the 1.16 data-driven biome path; the
primer explains its timing during data-pack parsing. Use the event bus and
priority required by the exact target and other mods' modifications.

The checked 1.16 source also adds `AddReloadListenerEvent` in the
`net.minecraftforge.event` package; the 1.15 source has no class at that path.
Its `addListener(IFutureReloadListener)` method adds a server-side listener for
each resource reload, and the event source documents it on
`MinecraftForge.EVENT_BUS`. This is a distinct registration path from mod
lifecycle events.

## Dimension and registry APIs

The Forge 1.15 source contains `net.minecraftforge.common.DimensionManager`;
the checked 1.16 source does not contain that class at the same path. The
primer describes dimensions as data-driven and uses `RegistryKey` to identify
worlds in 1.16. Do not replace every `DimensionManager` call with one guessed
method: identify whether the code registers a dimension, looks up a world, or
accesses dimension data, then use the selected target's registry and side
access pattern. Dynamic registries are not all available on both logical sides.

The primer also identifies `RegistryKey` and dynamic registries as new 1.16
concepts. Its examples are not a complete import or signature table. The
package and readable names depend on the mapping set; resolve them against the
mapped sources for the exact target MDK.

## Mod-loading context and documentation discrepancy

The checked 1.15 and 1.16 MDK examples both import and use
`FMLJavaModLoadingContext.get().getModEventBus()`. This is not a change between
those example sources. However, the Forge 1.16 documentation's lifecycle
example uses `FMLModLoadingContext.get().getModEventBus()`. The source and
documentation examples disagree; the conflict is recorded in the
[Forge 1.16 documentation
reference](../../../../references/forge-documentation-1.16.md).
Do not treat either sample as a universal migration rule; verify the exact
target MDK and retain the discrepancy for maintainer review.

## Core-game imports and method signatures

This comparison does not provide an exhaustive vanilla import or signature
map. The primer's 1.15.2-to-1.16.5 examples identify areas to inspect, but
class and method names vary with mappings, and 1.16.2 introduced additional
world-generation changes within the 1.16 release line.

For each affected call site, compare the 1.15 and selected 1.16 mapped source
declarations. Record the declaring class, import/package, parameter and return
types, mapping set, and behavior. Classify each result as a mapping-only rename,
package move, signature change, removal, or behavior change. Keep an unresolved
entry marked **needs confirmation** instead of publishing a guessed replacement.
