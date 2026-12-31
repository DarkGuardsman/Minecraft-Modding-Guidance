# Migration verification

Use the [testing guidance](../../../../development/testing/README.md) and this
route's API-specific checklists to verify the behavior of the actual mod.

## Build and runtime checks

- Build from a clean checkout with the exact target Minecraft, Forge, mappings,
  Gradle wrapper, and JVM recorded in the project.
- Compare changed overrides, event handlers, Forge helpers, and imports with the
  selected target source. For each, record whether the difference is a mapping
  rename, signature or package change, removal, or behavior change; then verify
  the affected feature at runtime.
- Start the development client and, when supported, a dedicated server. Exercise
  a representative path through registration, recipes and tags, networking,
  capabilities, and other systems used by the mod.
- Test custom model loaders and all affected block, item, entity, tile-entity,
  particle, and GUI rendering paths. Check model loading and appearance in-game;
  compilation alone does not verify rendering or resource loading.
- Compare the target behavior with the recorded 1.14 baseline, including
  dedicated-server startup for mods intended to run there.

## Save and data checks

- Use copies of representative 1.14 worlds and check mod-owned content,
  tile-entity data, capabilities, and world data the mod depends on.
- Verify that old data loads as intended and that newly saved target data can be
  loaded again. Record supported conversions and behavior for data that cannot
  be converted.
- Keep the source and expected fixtures separate, and record each fixture's
  version and purpose as required by the testing guidance.

## Completion record

For every subsystem used by the mod, record one of: **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Do not mark the port
complete while model loading, rendering, saved-data compatibility, or another
user-visible feature remains unverified.
