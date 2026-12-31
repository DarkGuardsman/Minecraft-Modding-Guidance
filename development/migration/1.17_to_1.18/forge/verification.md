# Migration verification

Use the [testing guidance](../../../../development/testing/README.md) and this
route's API-specific checks to verify the behavior of the migrated mod.

## Build and runtime checks

- Build from a clean checkout with the exact target Minecraft and Forge
  builds, mappings, Gradle wrapper, and Java 17 toolchain recorded in the
  project.
- Compare changed imports, event handlers, helpers, and overrides with the
  target source. Record whether each difference is a mapping rename, package
  move, signature change, removal, or behavior change.
- Start the development client and, when supported, a dedicated server.
  Exercise registrations, menus, networking, capabilities, and other paths the
  mod uses.
- Test block-entity persistence, tooltip behavior, and each custom rendering
  stage in-game. Check client-only loading and render ordering, not only
  compilation.

## World and data checks

- Test copies of representative 1.17.1 worlds. Check mod blocks, items, block
  entities, capabilities, dimensions, and mod-owned data before and after
  saving and reopening the target world.
- For mods that add or change world generation, create fresh 1.18.2 worlds.
  Verify generation below zero and above the old height range, as well as
  biomes, features, structures, and dimensions used by the mod.
- Check transitions between old and newly generated chunks, and inspect logs
  for resource parsing, registration, and compatibility errors.
- Keep source and expected fixtures separate and record each fixture's source
  version and purpose.

## Completion record

For every subsystem used by the mod, record one of: **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Do not mark the port
complete while world generation, menus, rendering, block-entity persistence,
saved data, or another user-visible feature remains unverified.
