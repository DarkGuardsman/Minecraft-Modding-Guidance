# API changes

NeoForge 20.2 was a loader and tooling transition, not just a renamed Forge
artifact. The official 20.2 announcement and migration articles document the
changes below. The package and EventBus changes are scoped to the 20.2 line;
the registry comparison is specifically from the rework released in
`20.2.59-beta`. Verify each item against the exact target build and mappings.

## Packages, mappings, and build tooling

- NeoForge changed its packages from `net.minecraftforge` to
  `net.neoforged`, and changed its loader mod ID from `forge` to `neoforge`.
  Update imports and dependency metadata by their meaning; do not bulk-replace
  `forge` in tag IDs or other resource names.
- The initial 20.2 announcement describes Mojang mappings throughout and a
  rewritten Gradle plugin named NeoGradle. Use the matching MDK and classify
  changed names by comparing mapped source, rather than assuming each import
  change is also a Minecraft API change.
- The announcement includes a class/package rename list and a Java remapping
  script. Use automated changes as a starting diff, then review the result;
  a package remap does not cover API or behavior changes.

## Event bus

The [NeoForge EventBus migration article](../../../../references/neoforge-eventbus-20.2.md)
records these 20.2 changes:

- EventBus packages moved from `net.minecraftforge.eventbus` to
  `net.neoforged.bus`; the API package is `net.neoforged.bus.api`.
- Custom cancellable events implement `ICancellableEvent` instead of using
  `@Cancelable`. `post` returns the event object, so callers that used its
  previous boolean result must check `isCanceled()` on the returned event.
- `@SubscribeEvent` discovery and registration semantics changed: inherited
  subscriber methods are no longer inherited, static-ness must match whether
  a class or object is registered, and registration of a type with no
  subscriber method is an error.
- Mod-bus events implementing `IModBusEvent` cannot be registered on the
  game-wide NeoForge event bus. Recheck each listener's intended bus and
  method registration.

These are representative EventBus changes, not a complete list of event
class moves or behavior changes. Review every custom event, subscriber, and
listener against the target source.

## Registry rework

The [registry migration article](../../../../references/neoforge-registry-rework-20.2.md)
documents the update in NeoForge `20.2.59-beta`. In builds containing that
rework, `IForgeRegistry` is replaced by vanilla `Registry`; vanilla registries
are accessed through `BuiltInRegistries`, and NeoForge registries through
`NeoForgeRegistries`. `RegistryObject` is replaced by `DeferredHolder` (or a
`Supplier` when holder operations are not needed).

Continue using `RegisterEvent` and `DeferredRegister` according to the target
API. This comparison does not imply the rework exists in every early 20.2
build; check the selected artifact before using these replacement types.

## Scope and compatibility

This page covers selected NeoForge changes and does not provide an exhaustive
Forge-to-NeoForge source diff or a complete list of vanilla Minecraft 1.20.2
changes. Review the project's own APIs, integrations, and data against the
target. In particular, do not infer capability or networking replacements
from changes that NeoForged announced for later versions.
