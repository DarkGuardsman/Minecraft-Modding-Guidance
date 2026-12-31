# Content, resources, and saved data

Minecraft 1.18 changes [world generation](../../../../terms/minecraft-game/world-generation.md)
and expands the vertical generation range. Review handwritten and generated
resources as well as Java code; a successful compile does not validate resource
loading or old-world behavior.

## Metadata and generated resources

- Check `mods.toml` mod IDs, dependency ranges, version, and license against
  the target MDK and Forge version.
- Review blockstates, models, textures, recipes, loot tables, tags,
  localization, and `pack.mcmeta`. Update formats only as required by the
  selected target, and review generated-resource diffs.
- Check the target MDK's data-generation setup and run the project's data
  tasks when it uses generated assets or server data.

## World generation and dimensions

The [Minecraft 1.18 release notes](../../../../references/minecraft-java-1.18-release-notes.md)
describe expanded generation and build limits, new underground generation,
and terrain that varies independently of biome placement. Audit code and data
that assumes the old vertical range, including feature placement, height
queries, structures, custom biomes, dimensions, and configured world data.
Inspect the target's data-pack resources and APIs instead of copying 1.17
world-generation definitions unchanged.

- Create a fresh 1.18.2 world for every mod feature that adds or changes
  generation. Check heights below zero and above the old build range, biome
  placement, features, structures, and custom dimensions where used.
- Test copies of representative 1.17.1 worlds separately. Check generated
  chunk borders and mod content across the old/new terrain boundary; do not
  infer mod-owned compatibility from vanilla world upgrading.

## Saved data

- Test copies of worlds containing mod blocks and items, block entities,
  capabilities, dimensions, and mod-owned world data that the mod relies on.
- Verify old identifiers and serialized forms load, then save and reopen the
  target world. Test custom block-entity and capability serialization
  independently of successful world conversion.
- Keep source and expected fixtures separate and record each fixture's source
  version and purpose, following the
  [testing guidance](../../../../development/testing/README.md#fixtures-and-test-data).
