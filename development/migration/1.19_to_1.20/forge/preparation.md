# Preparation and build

The official Forge 1.20 porting index links three high-level primers covering
the intervening versions. Use the [1.19.2-to-1.19.3 primer](../../../../references/forge-porting-primer-1.19.2-to-1.19.3.md),
[1.19.3-to-1.19.4 primer](../../../../references/forge-porting-primer-1.19.3-to-1.19.4.md),
and [1.19.4-to-1.20 primer](../../../../references/forge-porting-primer-1.19.4-to-1.20.md)
as separate checklists, then confirm each API against the exact target. They
are not an exhaustive end-to-end 1.19.2-to-1.20.1 migration specification.

## Record a baseline

- Keep the working 1.19 branch or workspace intact while porting. Record the
  Minecraft and Forge builds, mappings, Gradle wrapper, and JVM.
- Build and exercise the source mod on a client and dedicated server so target
  behavior can be compared with a known baseline.
- Inventory creative-tab registration and item population, `SimpleChannel`
  message consumers, capability constants, item-use callbacks, sapling/tree
  growth handlers, model transforms, GUI drawing helpers, custom damage
  sources, spawn events, data generation, and code that reads or writes saved
  data.
- Preserve representative worlds and resource/data-pack fixtures before
  changing identifiers, serialized formats, or generated resources.

## Select and set up the target

- Pin the exact target Minecraft and Forge builds, mappings, Gradle wrapper,
  and JVM. Use the target Forge MDK and inspect its build files and run
  configurations rather than copying the 1.19 setup unchanged.
- The [Forge 1.20 documentation](../../../../references/forge-documentation-1.20.md)
  requires Java 17. Verify the selected MDK's Gradle and ForgeGradle
  requirements and use the same toolchain locally and in CI.
- Check changed imports and signatures in the target's mapped source. Classify
  each difference as a mapping rename, package move, API change, removal, or
  behavior change; consult the [source comparison](api-changes.md) for the
  selected verified examples.
- Check `mods.toml`, dependency ranges, and metadata against the exact target
  Forge build.
