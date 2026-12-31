# Preparation and build

The [porting primer](../../../../references/forge-porting-primer-1.15-to-1.16.md)
covers 1.15.2 to 1.16.5 and describes itself as high-level and non-exhaustive.
Use it to identify likely work, then check every detail against the selected
Forge target. Do not treat all 1.16.x releases as having the same
world-generation or mapping behavior.

## Record a baseline

- Keep the working 1.15 branch or workspace intact while porting.
- Record the exact source Minecraft and Forge builds, mappings, Gradle wrapper,
  and JVM. Build and exercise the source mod's supported client and server
  features so the port can be compared with known behavior.
- Inventory custom biomes, dimensions, world-generation features, structures,
  dimension lightmap changes, renderers, data serializers, and any code that
  reads or writes world or capability data. Record event listeners, Forge
  helpers, imports, and overridden method signatures as well.

## Select and set up the target

- Pin the exact Minecraft, Forge, mappings, Gradle wrapper, and JVM in the
  target build. Use the MDK for the selected Forge build and inspect its run
  configurations and tasks rather than copying the 1.15 build setup unchanged.
- Review `mods.toml`: Forge's 1.16 documentation says the `license` field became
  required in 1.16. Choose and record the license that applies to the mod.
- If targeting 1.16.5, decide whether to use the Mojang mapping set used by its
  MDK. Forge documents that methods and fields use Mojang names there, while
  class names remain MCP names. Treat this as a source-level name change, not a
  behavior change, and verify any migration against the exact MDK.
- Keep a clean source-version build and compare it with a clean target-version
  build. The project's own build files determine its mappings and toolchain.

## Mark version boundaries

The primer identifies major world-generation changes in 1.16.2 and discusses
the 1.16.5 mapping setup. For targets before 1.16.2, verify world-generation
code against that target instead of assuming the later data-driven system.
Likewise, do not assume the 1.16.5 mapping defaults apply to an earlier 1.16.x
MDK.

Use the [source-checked API comparison](api-changes.md) as a starting point for
Forge changes. It covers selected source commits, not every Forge build in the
1.15.x or 1.16.x ranges.
