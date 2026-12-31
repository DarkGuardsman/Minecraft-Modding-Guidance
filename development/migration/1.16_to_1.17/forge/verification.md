# Migration verification

Use the [testing guidance](../../../../development/testing/README.md) and this
route's API-specific checklists to verify the behavior of the actual mod.

## Build and runtime checks

- Build from a clean checkout using the exact target Minecraft, Forge,
  mappings, Gradle wrapper, and Java 16 toolchain recorded in the project.
- Compare changed imports, event handlers, Forge helpers, and overrides with
  the target source. Classify each as a mapping rename, package move, signature
  change, removal, or behavior change; verify each used path at runtime.
- Start the development client and, when supported, a dedicated server.
  Exercise registration, networking, capabilities, recipes, and other paths the
  mod uses.
- Test block entities, custom tools and tiers, renderers, overlays, and
  shaders when present. Compilation alone does not verify client-only loading
  or correct in-game behavior.

## World and data checks

- Use copies of representative 1.16.5 worlds. Check mod blocks, items, block
  entities, capabilities, dimensions, and world data before and after saving
  and reopening the target world.
- For mods that add world generation, create a fresh target world and verify
  the expected biomes, features, structures, and dimensions.
- Verify valid and invalid data inputs used by the mod's JSON, tags, recipes,
  and serializers; inspect logs for parse, registration, and compatibility
  errors.
- Keep source and expected fixtures separate and record each fixture's source
  version and purpose.

## Completion record

For every subsystem used by the mod, record one of: **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Do not mark the port
complete while capabilities, tool behavior, block entities, saved data,
rendering, or another user-visible feature remains unverified.
