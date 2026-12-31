# Migration verification

Use the [testing guidance](../../../../development/testing/README.md) and the
source-specific checks in this route to verify the migrated mod.

## Build and runtime checks

- Build from a clean checkout using the exact target Minecraft and Forge
  builds, mappings, Gradle wrapper, and Java toolchain recorded by the
  project.
- Compare changed imports, event handlers, helpers, and overrides with the
  mapped target. Record whether each difference is a mapping rename, package
  move, signature change, removal, or behavior change.
- Start the development client and a dedicated server. Exercise registrations,
  menus, networking, capabilities, integrations, and other features the mod
  uses; inspect logs for missing registrations and resource errors.
- Test creative-tab contents on the client and verify dedicated-server
  startup separately. Exercise each packet in both directions and confirm its
  handler accesses game state on the intended thread.
- For item-use, growth-event, or rendering changes, test the actual in-game
  action rather than relying on compilation or an event's class being present.

## Data and world checks

- Load target data packs and inspect their logs. Validate `pack.mcmeta`, loot
  conditions, advancement triggers, recipes, tags, and generated resources.
- Test copies of representative 1.19.2 worlds and verify mod content before
  and after saving and reopening them in the target.
- For mods that change world generation, generate fresh target worlds and
  reload data packs; check features, structures, biome selection, and mob
  spawns in the biomes the mod targets.
- Keep source and expected fixtures separate and record each fixture's source
  version and purpose.

## Completion record

For every subsystem used by the mod, record one of: **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Keep the primer/source
discrepancy about sapling growth explicit until the exact target build has
been checked.
