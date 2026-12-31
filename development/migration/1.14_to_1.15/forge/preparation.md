# Preparation and build

Use the 1.14-to-1.15 [porting primer](../../../../references/forge-porting-primer-1.14-to-1.15.md)
to identify likely rendering work. It describes little change outside rendering;
treat that as an inventory, not a guarantee that every non-rendering API is
unchanged.

## Record a baseline

- Keep the working 1.14 branch or workspace intact while porting.
- Record the exact source Minecraft and Forge builds, mappings, Gradle wrapper,
  and JVM. Build and exercise the source mod's supported client and server
  features so the port can be compared with known behavior.
- Inventory custom model loading, block and item models, block render layers,
  tile-entity and entity renderers, particles, GUI rendering, and any direct
  `GlStateManager` or OpenGL calls. Also inventory event listeners, overridden
  methods, and Forge helper APIs used by the mod.

## Select and set up the target

- Pin the exact Minecraft, Forge, mappings, and Gradle wrapper versions in the
  target build. Use the 1.15 MDK for its matching build and inspect its run
  configurations and tasks rather than copying the 1.14 build setup unchanged.
- Check the JVM used by Gradle and the project's configured Java language level
  against the target MDK. The Forge 1.15 documentation identifies
  `src/main/resources/META-INF/mods.toml` as the mod metadata location; review
  its mod ID, version, and dependency ranges for the selected target.
- Keep a clean source-version build and compare it with a clean target-version
  build. The project's own build files determine its mappings and toolchain.

## Use the prior-version guidance carefully

The repository's [Forge 1.14 pages](../../../../minecraft/code/forge/1.14/README.md)
describe 1.14 behavior and may help locate existing mod patterns. They are not a
1.15 API guarantee. For changed rendering call sites, compare against the
target-version source and examples shipped with the selected MDK; do not make
mechanical name substitutions without verifying behavior.

Use the [source-checked API examples](api-changes.md) as a starting inventory,
not as a complete list of changes for every 1.14.x or 1.15.x build.
