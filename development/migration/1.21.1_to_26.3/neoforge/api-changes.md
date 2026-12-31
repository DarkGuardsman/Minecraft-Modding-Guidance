# API changes

The checkpoints below combine selected vanilla changes from the NeoForged
primers with loader-specific changes from NeoForge release announcements.
Vanilla primers are high-level and non-exhaustive. Verify signatures and
behavior in the mapped sources for the exact target build.

## Minecraft 1.21.x

- **1.21.1 → 1.21.2:** The vanilla recipe system moved to registry-based recipe
  access; review recipe lookups, recipe serializers, and custom recipe data.
  NeoForge's 21.2 notes also record registry method renames, block-entity
  construction changes, and methods moved from `Level` to `ServerLevel`.
  Recheck client/server call sites and holder-vs-value return types.
- **1.21.2 → 1.21.3:** No separate 1.21.3 primer is referenced in this route.
  Compare the exact 21.2 and 21.3 target sources; do not infer API stability
  from the version numbering. The 1.21.4 primer covers either version as its
  source.
- **1.21.2 or 1.21.3 → 1.21.4:** The vanilla primer covers both source
  versions. NeoForge split `GatherDataEvent` into client and server events and
  replaced the single `data` run with `clientData` and `serverData`; update
  data-provider registration and Gradle runs together.
- **1.21.4 → 1.21.5:** Review the vanilla block and item model rework. NeoForge
  split client-only and common code, so update moved imports and check that
  client classes are not loaded by dedicated-server code.
- **1.21.5 → 1.21.6:** Audit entity rendering against the render-state model;
  the NeoForge 21.9 release notes identify entity renderers as having moved to
  render states in Minecraft 1.21.6. Check renderer signatures and render
  submission in target sources.
- **1.21.6 → 1.21.7:** Review the 1.21.7 vanilla primer for signature,
  rendering, and data changes used by the mod. Treat its additions and removals
  as a search checklist, not evidence that an unused API needs migration.
- **1.21.7 → 1.21.8:** Review the 1.21.8 primer and pack changes. Its selected
  additions include `GraphicsWorkarounds`; verify any graphics workaround or
  rendering code against the target implementation.
- **1.21.8 → 1.21.9:** This is a major NeoForge checkpoint. FML state access
  moved behind `FMLLoader.getCurrent()` with `FMLEnvironment` accessors for
  common checks; runtime dependency handling changed; and NeoForge's transfer
  APIs were reworked in 21.9.1-beta. Level rendering now separates state
  extraction from submission, `RenderHighlightEvent` was removed in favor of
  `ExtractBlockOutlineRenderStateEvent`, and key-mapping categories are
  `KeyMapping.Category` values registered with
  `RegisterKeyMappingsEvent#registerCategory`. See the exact 21.9 notes before
  changing code that uses these systems.
- **1.21.9 → 1.21.10:** Apply the 1.21.10 vanilla primer to used methods and
  data. For example, `BlockBehaviour#entityInside` gains a boolean argument;
  check the exact target signature and any overrides.
- **1.21.10 → 1.21.11:** NeoForge's release notes rename vanilla render types
  into `RenderTypes`, replace `BakedQuad`'s encoded integer array with explicit
  fields, and change model-light metadata: use `light_emission` rather than
  `block_light` or `sky_light` under `neoforge_data`. Verify model generation
  and custom baked-quad code.

## Minecraft 26.x

- **1.21.11 → 26.1:** Minecraft removed obfuscation, and NeoForge changed its
  version format. Update the Gradle plugin and wrapper from the exact MDK;
  Minecraft 26.1 uses Java 25, and the 26.1 release announcement states
  Gradle 9.1 or newer for its documented toolchain. Revisit mappings, source
  names, access transformers, mixins, and build scripts rather than carrying
  forward 1.21.11 assumptions.
- **26.1 → 26.2:** The vanilla primer includes extensive rendering changes,
  changes to shape outlines, and a `StructureProcessor` API redesign. Locate
  each used renderer, processor, and GUI hook in the exact target source. This
  route does not claim a complete NeoForge-specific 26.2 API comparison.
- **26.2 → 26.3:** Review the vanilla primer's tag and API changes, including
  renamed or removed tags such as `convertable_to_mud` →
  `convertible_to_mud`, and removal of `brewing_fuel`. Check custom datapack
  content, world-generation data, and any code using listed removals. Confirm
  NeoForge-specific changes in the exact 26.3 sources; they are not covered by
  the vanilla primer.

## Source scope

The vanilla primers cover Minecraft classes, not NeoForge:
[1.21.2](../../../../references/neoforge-migration-primer-1.21.2.md),
[1.21.4](../../../../references/neoforge-migration-primer-1.21.4.md),
[1.21.5](../../../../references/neoforge-migration-primer-1.21.5.md),
[1.21.6](../../../../references/neoforge-migration-primer-1.21.6.md),
[1.21.7](../../../../references/neoforge-migration-primer-1.21.7.md),
[1.21.8](../../../../references/neoforge-migration-primer-1.21.8.md),
[1.21.9](../../../../references/neoforge-migration-primer-1.21.9.md),
[1.21.10](../../../../references/neoforge-migration-primer-1.21.10.md),
[1.21.11](../../../../references/neoforge-migration-primer-1.21.11.md),
[26.1](../../../../references/neoforge-migration-primer-26.1.md),
[26.2](../../../../references/neoforge-migration-primer-26.2.md), and
[26.3](../../../../references/neoforge-migration-primer-26.3.md). Consult the
corresponding release references for [NeoForge 21.2](../../../../references/neoforge-21.2-release.md),
[21.4](../../../../references/neoforge-21.4-release.md),
[21.5](../../../../references/neoforge-21.5-release.md),
[21.9](../../../../references/neoforge-21.9-release.md),
[21.11](../../../../references/neoforge-21.11-release.md), and
[26.1](../../../../references/neoforge-26.1-release.md). These are selected
release notes, not a full diff of every loader patch.
