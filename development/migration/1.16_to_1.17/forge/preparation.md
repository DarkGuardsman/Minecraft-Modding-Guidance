# Preparation and build

The [porting primer](../../../../references/forge-porting-primer-1.16-to-1.17.md)
covers 1.16.5 to 1.17 and identifies itself as high-level and non-exhaustive.
Use it to identify likely work, then confirm each item against the exact Forge
target and its mapped Minecraft sources.

## Record a baseline

- Keep the working 1.16 branch or workspace intact while porting.
- Record the exact source Minecraft and Forge builds, mappings, Gradle wrapper,
  and JVM. Build and exercise the source mod's client and server features so
  the target can be compared with known behavior.
- Inventory block entities, capabilities and their serializers, custom tool
  tiers and harvest behavior, block overrides, HUD overlays, shaders, events,
  world generation, data generation, and code that reads or writes saved data.

## Select and set up the target

- Pin the exact target Minecraft and Forge builds, mappings, Gradle wrapper,
  and JVM. Use the MDK for that Forge build and inspect its run configurations
  and build files instead of copying the 1.16 setup unchanged.
- Forge's 1.17 migration primer requires Java 16 and ForgeGradle 5 or later.
  Verify the required toolchain and Gradle configuration in the selected MDK.
- Plan for the mapping transition: 1.16.5 source commonly uses MCP class names
  alongside Mojang method and field names, while the 1.17 source uses Mojang
  class names as well. Keep mapping-only changes distinct from API or behavior
  changes; do not apply a global rename without checking the target source.
- Review the source-checked [API examples](api-changes.md) as a starting
  inventory. They compare Forge `1.16.5-36.2.39` and `1.17.1-37.1.1`; other
  Forge builds in those Minecraft release lines may differ.
