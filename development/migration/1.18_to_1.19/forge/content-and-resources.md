# Content, resources, and saved data

Minecraft 1.19 changes data-pack behavior and adds world and gameplay content.
Review handwritten and generated resources as well as Java code; a successful
compile does not validate resource loading or old-world behavior.

## Metadata and generated resources

- Check `mods.toml` mod IDs, dependency ranges, version, and license against
  the target MDK and Forge version.
- The [Minecraft 1.19 release notes](../../../../references/minecraft-java-1.19-release-notes.md)
  describe pack-filter support in `pack.mcmeta` and the location-predicate
  field change from `feature` to `structure`. Review those data resources
  against the target rather than changing only a pack-format number.
- Review blockstates, models, textures, recipes, loot tables, tags,
  localization, and generated-resource diffs. Regenerate assets and server
  data using the target MDK when the project uses data generation.
- Review data-driven biome modifiers and their registry IDs, biome selectors,
  feature references, and spawn entries. The Forge 1.19 source reference
  records the pinned implementation used for the API comparison.

## World generation and saved data

- Audit custom biome, feature, structure, dimension, and configured world data.
  Update `BiomeLoadingEvent` logic as described in the
  [API comparison](api-changes.md); test biome modifiers in newly generated
  chunks after data reload.
- Exercise new 1.19 biomes and vanilla content only where the mod depends on
  biome selection, tags, loot, entity behavior, or world-generation placement.
  Check resource parsing and logs for missing or invalid IDs.
- Test copies of representative 1.18.2 worlds containing mod blocks, items,
  block entities, capabilities, dimensions, and mod-owned data. Verify old
  identifiers and serialized forms load, then save and reopen the 1.19.2
  world; vanilla world upgrading does not establish mod-owned compatibility.
- Keep source and expected fixtures separate and record each fixture's source
  version and purpose, following the
  [testing guidance](../../../../development/testing/README.md#fixtures-and-test-data).
