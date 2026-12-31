# Migration verification

Use the [testing guidance](../../../../development/testing/README.md) and this
route's API-specific checklists to verify the behavior of the actual mod.

## Build and runtime checks

- Build from a clean checkout with the exact target Minecraft, Forge, mappings,
  Gradle wrapper, and JVM recorded in the project.
- Compare changed Forge event handlers, helpers, imports, and overrides with
  the target source. Record whether each difference is a mapping rename,
  signature or package change, removal, or behavior change; verify each used
  path at runtime.
- Start the development client and, when supported, a dedicated server. Exercise
  representative registration, event, networking, capability, recipe, and
  other paths used by the mod.
- Test custom models and all affected renderers in-game. Check rendering
  signatures and client-only loading; compilation alone does not verify model
  resources or dedicated-server compatibility.
- Review the 1.16.2 world-generation boundary and the 1.16.5 mapping boundary
  if either applies to the selected source or target build.

## World and data checks

- For mods that add or change world generation, create fresh worlds on the
  target build and verify biome placement, structures, features, dimensions,
  and any data-pack reload behavior the mod uses.
- Use copies of representative 1.15 worlds and check mod-owned content,
  capabilities, dimensions, and world data the mod depends on. Compare behavior
  before and after saving and reopening the target world.
- Exercise valid and invalid data inputs used by the mod's codecs or JSON
  resources, and inspect logs for parsing errors or partial results.
- Keep source and expected fixtures separate, and record each fixture's
  version and purpose as required by the testing guidance.

## Completion record

For every subsystem used by the mod, record one of: **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Do not mark the port
complete while world generation, dimensions, rendering, saved-data compatibility,
or another user-visible feature remains unverified.
