# Verification

Use the [testing guidance](../../../../development/testing/README.md) with
the exact NeoForge and Minecraft builds selected for the port.

## Build and runtime

- Build from a clean checkout with the recorded JDK, Gradle wrapper, MDK,
  Minecraft version, and NeoForge version.
- Launch a development client and dedicated server. Exercise registration,
  events, networking, capabilities, integrations, and client-only features
  that the project uses; inspect logs for errors and missing content.
- Test every event listener on its intended bus and verify cancellation,
  event results, and ordering where the mod depends on them.
- If supporting both Forge and NeoForge, build each target independently and
  test the matching artifact with its loader.

## Data and worlds

- Validate `pack.mcmeta`, data/resource-pack resources, generated resources,
  and data reloads with the target game. Confirm the expected 1.20.2 pack
  format and inspect logs for rejected data.
- Test copied 1.20.1 worlds, then save and reopen them. Check representative
  modded blocks, items, entities, registries, capabilities, and world data.
- Keep baseline fixtures read-only and record each fixture's source version
  and purpose. Generate fresh worlds as well when the mod changes world
  generation.

## Completion record

For every subsystem used by the project, record **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Keep EventBus and
registry conclusions tied to the exact NeoForge artifact that was tested.
