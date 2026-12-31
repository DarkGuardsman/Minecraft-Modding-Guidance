# Code and runtime changes

The [porting primer](../../../../references/forge-porting-primer-1.12-to-1.14.md)
lists API changes across 1.13 and 1.14. The pages below describe the destination
side; confirm names and signatures in the exact Forge source selected for the
port.

## Registration and lifecycle

- Move registrations to the 1.14 registry flow. Forge 1.14 guidance documents
  `DeferredRegister` and `RegistryEvent.Register` on the mod event bus; registered
  objects should be referenced lazily through `RegistryObject` or the documented
  alternative. See [registering content](../../../../minecraft/code/forge/1.14/registering-content.md).
- Audit event subscribers and their buses. The 1.14 source reference confirms
  `FMLJavaModLoadingContext` as the mod event-bus context; the official
  documentation has a conflicting class name on one page. See
  [events and load stages](../../../../minecraft/code/forge/1.14/events-and-load-stages.md)
  and [MinecraftForge source 1.14.x](../../../../references/minecraftforge-source-1.14.md).
- Review code that communicates with other mods during lifecycle events. The
  1.14 guidance says mod load stages run in parallel; use the documented work
  queue for main-thread work and avoid unsynchronized cross-mod calls.

## Sides, packets, and rendering

- Rework the old `@SideOnly` and `SidedProxy` patterns instead of changing names
  mechanically. The primer lists `@OnlyIn(Dist.CLIENT)` and `DistExecutor` as
  1.14-era counterparts; keep client-only classes out of dedicated-server
  loading paths. See [sides](../../../../minecraft/code/forge/1.14/sides.md).
- Port custom packet registration to 1.14 `SimpleChannel` and check message
  registration, encoders, decoders, and handlers against the target networking
  guide. In 1.14, packet handlers use `NetworkEvent.Context.enqueueWork` for game
  work; the checked Forge source disagrees with old class names in the
  documentation sample. See
  [networking](../../../../minecraft/code/forge/1.14/networking.md) and
  [MinecraftForge source 1.14.x](../../../../references/minecraftforge-source-1.14.md).
- Recheck custom models, renderers, particles, input, and screens against the
  target API. The primer lists rendering and particle API changes, while the
  repository's 1.14 rendering guidance warns that some official examples use
  older names. See [rendering](../../../../minecraft/code/forge/1.14/rendering.md)
  and [UI code](../../../../minecraft/code/forge/1.14/ui/README.md).

## Areas needing targeted research

- **World generation:** the primer describes this as a major change, notes
  threaded generation, and leaves its details as work in progress. The local
  Forge 1.14 coverage index also lists world generation as uncovered. Treat the
  exact API and thread-safety requirements as unverified until checked against
  the target source and tested in a generated world. See
  [Forge 1.14 coverage gaps](../../../../minecraft/code/forge/1.14/coverage-gaps.md).
- **Configuration and commands:** the local coverage index says these topics
  have no Forge 1.14 summary page. Inventory their use in the old mod and verify
  replacements from the selected 1.14 source; this guide does not prescribe an
  unverified API.
