# Preparation and build

Forge's [1.18 porting index](../../../../references/forge-documentation-1.18.md)
does not list a dedicated 1.17-to-1.18 primer. Use the exact source and target
builds, and treat the source-checked [API comparison](api-changes.md) as a
scoped set of examples rather than a complete list.

## Record a baseline

- Keep the working 1.17 branch or workspace intact while porting.
- Record the source Minecraft and Forge builds, mappings, Gradle wrapper, and
  JVM. Build and exercise the source mod's client and server features so the
  target can be compared with known behavior.
- Inventory block entities and their NBT code, menus, client rendering and
  tooltip events, capabilities, custom world generation, dimensions, generated
  resources, and code that reads or writes saved data.
- Identify hard-coded Y-coordinate assumptions, including values based on the
  old world floor or build limit.

## Select and set up the target

- Pin the exact target Minecraft and Forge builds, mappings, Gradle wrapper,
  and JVM. Use that Forge build's MDK and inspect its run configurations and
  build files rather than copying the 1.17 setup unchanged.
- Forge's 1.18 documentation requires Java 17; the 1.17 documentation
  specifies Java 16. Update the development and CI toolchains to Java 17, then
  verify the selected MDK's Gradle and ForgeGradle requirements.
- Both documentation versions describe Mojang's official mappings. Still
  compare each changed name with the mapped target source and classify it as a
  mapping change, package move, API change, or behavior change.
- Check the target metadata and dependency ranges, including `mods.toml`,
  against the exact target version instead of copying version values from an
  example.
