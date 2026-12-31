# Migration verification

Use the [testing guidance](../../../../development/testing/README.md) and this
route's API-specific checks to verify the behavior of the migrated mod.

## Build and runtime checks

- Build from a clean checkout with the exact target Minecraft and Forge
  builds, mappings, Gradle wrapper, and Java toolchain recorded in the
  project.
- Compare changed imports, event handlers, helpers, and overrides with the
  target source. Record whether each difference is a mapping rename, package
  move, signature change, removal, or behavior change.
- Start the development client and a dedicated server. Exercise registrations,
  menus, networking, capabilities, integrations, and other paths the mod uses.
- If the mod handles player chat, test message display and delivery in
  multiplayer with the target chat behavior; also inspect client and server
  logs for rejected or altered messages.

## World and data checks

- Test copies of representative 1.18.2 worlds. Check mod blocks, items, block
  entities, capabilities, dimensions, and mod-owned data before and after
  saving and reopening the target world.
- For mods that modify world generation, create fresh 1.19.2 worlds and
  reload data packs. Verify biome selection, placed features, structures, and
  mob spawns in the biomes the mod targets.
- Verify every migrated biome modifier's resource ID and registry entry, and
  inspect logs for data parsing, missing references, duplicate registrations,
  and compatibility errors.
- Keep source and expected fixtures separate and record each fixture's source
  version and purpose.

## Completion record

For every subsystem used by the mod, record one of: **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Do not mark the port
complete while world generation, registry events, chat behavior, saved data,
or another user-visible feature remains unverified.
