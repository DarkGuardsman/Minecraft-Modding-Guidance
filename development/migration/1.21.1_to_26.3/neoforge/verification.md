# Verification

Use the [testing guidance](../../../../development/testing/README.md) with the
exact Minecraft, NeoForge, JDK, Gradle, and build-plugin versions selected for
each stage.

## Build and runtime

- Build from a clean checkout at each staged target, or record the exact
  comparison sources used for a direct port to 26.3.
- Launch a development client and dedicated server. Exercise registries,
  recipes, events, networking, capabilities, integrations, data generation,
  and client-only features that the project uses; inspect logs for errors.
- Test event bus, cancellation, ordering, thread, and logical-side behavior
  where the mod depends on those contracts.
- For the 26.1 transition, verify the target JDK and Gradle wrapper from the
  MDK. For all targets, verify plugin, mappings, dependencies, and run
  configurations against the exact target build.

## Data, rendering, and saves

- Run both data-generation targets where applicable and validate generated
  recipes, models, tags, and pack data with a game data reload.
- Exercise custom block/item/entity renderers at the appropriate stages;
  include 1.21.6 and later render-state paths, 1.21.9 render submission, and
  1.21.11 baked-quad changes when used.
- Load copies of representative 1.21.1 saves at each supported target stage,
  save them, and reopen them. Generate fresh worlds as well when the mod adds
  or changes world-generation content.
- Test all supported NeoForge/Minecraft targets with their matching MDKs and
  artifacts. Do not claim compatibility based only on a successful compile.

## Completion record

For every subsystem used by the project, record **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Tie compatibility
claims to the exact Minecraft, NeoForge, Java, and build-tool versions tested.
