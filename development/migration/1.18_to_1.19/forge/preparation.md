# Preparation and build

Forge's [1.19 porting index](../../../../references/forge-documentation-1.19.md)
does not list a dedicated 1.18-to-1.19 primer. Use the exact source and target
builds, and treat the source-checked [API comparison](api-changes.md) as a
scoped set of examples rather than a complete list.

## Record a baseline

- Keep the working 1.18 branch or workspace intact while porting.
- Record the source Minecraft and Forge builds, mappings, Gradle wrapper, and
  JVM. Build and exercise the source mod on a client and a dedicated server so
  you can compare target behavior with a known baseline.
- Inventory `BiomeLoadingEvent` handlers, direct registry-event handlers,
  `DeferredRegister` usage, custom world generation, data generation, chat
  hooks, network messages, and code that reads or writes saved data.
- Save representative world and data-pack fixtures before changing formats
  or registration code.

## Select and set up the target

- Pin the exact target Minecraft and Forge builds, mappings, Gradle wrapper,
  and JVM. Use that Forge build's MDK and inspect its run configurations and
  build files rather than copying the 1.18 setup unchanged.
- Forge's 1.18 and 1.19 documentation both require Java 17. Verify the
  selected MDK's Gradle and ForgeGradle requirements and use the same
  toolchain in local development and CI.
- Both documentation versions describe Mojang's official mappings. Compare
  changed names with the mapped target source and classify each as a mapping
  change, package move, API change, removal, or behavior change.
- Check the target metadata and dependency ranges, including `mods.toml`,
  against the exact target build instead of copying version values from an
  example.
