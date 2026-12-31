# Migration verification

Use the [testing guidance](../../../../development/testing/README.md) and the
destination-specific pages in this guide to turn the port checklist into tests
for the mod's actual features.

## Build and runtime checks

- Build from a clean checkout with the exact target Forge, Minecraft, mappings,
  and Gradle wrapper recorded in the project.
- Start the development client and, if the mod supports servers, a dedicated
  server. The Forge 1.14 project-structure guidance recommends testing in a
  dedicated-server environment when the mod is intended to run there.
- Exercise a representative path through each migrated system: registration,
  block and item behavior, recipes and tags, models and language, menus,
  networking, capabilities, and rendering as applicable.
- Generate a new world and test world-generation behavior separately. Its 1.14
  API remains an investigation item in this guide, so a successful compile alone
  does not verify it.

## Save and data checks

- Use copies of representative 1.12.2 worlds; never use a player's only copy as
  a migration test. Check mod blocks, items, tile-entity data, capabilities,
  configuration, and any mod-owned world data that the mod relies on.
- For serialized-data tests, load an independently prepared old fixture and
  compare the result with a separately prepared expected fixture. Record each
  fixture's source, version, and purpose as required by the testing guidance.
- Confirm both that old content loads as intended and that newly saved data can
  be loaded again. If a data shape or identifier changes, document the supported
  conversion and the behavior for data that cannot be converted.

## Completion record

For every subsystem in the mod, record one of: **ported and verified**,
**not used**, **unsupported**, or **needs confirmation**. Do not mark the port
complete while world generation, old-world conversion, or another user-visible
feature remains unverified. Keep the final test results and known limitations
with the project's migration notes.
