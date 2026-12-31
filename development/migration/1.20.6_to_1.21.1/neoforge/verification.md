# Verification

Use the [testing guidance](../../../../development/testing/README.md) with the
exact Minecraft and NeoForge builds selected for the port.

## Build and runtime

- Build from a clean checkout with the recorded JDK, Gradle wrapper, mappings,
  build plugin, and target MDK.
- Launch a development client and dedicated server. Exercise the systems the
  project uses, including registries, events, networking, capabilities,
  integrations, and client-only features; inspect logs for errors.
- Test every event listener on its intended bus and verify cancellation,
  results, and ordering when the mod depends on them.
- If maintaining more than one Minecraft target, build and test each target
  with its matching MDK and artifact.

## Data and worlds

- Reload the mod's data packs and validate singularized resource/data paths,
  tags, recipes, loot tables, and generated resources.
- Test custom enchantments and any code that queries or applies enchantments.
- Load copies of representative 1.20.6 worlds in the target, save them, and
  reopen them. Check mod-owned data and records that rely on registry IDs.
- Generate fresh worlds as well when the mod changes world generation.

## Completion record

For every subsystem used by the project, record **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Keep API and data
compatibility conclusions tied to the exact target versions tested.
