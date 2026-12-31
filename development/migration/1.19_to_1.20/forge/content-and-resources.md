# Content, resources, and saved data

The [Minecraft 1.20 release notes](../../../../references/minecraft-java-1.20-release-notes.md)
record changes to data-pack and resource-pack formats and the removal of the
`update_1_20` feature flag. Review code, handwritten resources, generated
resources, and old saves together.

## Pack formats and gameplay data

- The Minecraft 1.20 release notes set the data-pack and resource-pack
  versions to `15`. Check the selected target's `pack.mcmeta` requirements
  before applying that value.
- The release notes rename the loot condition `alternative` to `any_of` and
  add `all_of`. Update affected loot tables and predicates, then load them in
  game and check logs for parsing errors.
- Review `placed_block`, `item_used_on_block`, and
  `allay_drop_item_on_block` advancement trigger data: their former fields are
  represented by a `location` field in 1.20. Check generated and handwritten
  advancement JSON.
- Review `smithing_trim` and `smithing_transform` recipes. In 1.20 their
  `template`, `base`, and `addition` ingredients can use arrays, including
  empty arrays to require an empty slot.
- If the mod serializes or transforms signs, item displays, structure rules,
  or loot results, check the 1.20 sign data format, item display orientation,
  block-entity modifier, and deterministic loot-sequence changes against the
  release notes and target data.
- Remove assumptions that 1.20 content remains experimental behind
  `update_1_20`; Minecraft 1.20 removes that feature flag and its built-in
  experimental data pack. Test worlds and data that previously enabled it.

## Resources, world generation, and saves

- Check `mods.toml`, dependency ranges, registry IDs, tags, blockstates,
  models, textures, localization, recipes, loot tables, and advancements.
  Regenerate data and assets with the target MDK when the project uses data
  generation, then review the diff.
- For world-generation mods, create new target worlds and reload data packs.
  Verify the intended features, structures, biome selection, and spawns in
  newly generated chunks; existing chunks do not test changed generation.
- Test copies of representative 1.19.2 worlds containing mod blocks, items,
  block entities, capabilities, dimensions, and mod-owned data. Verify that
  identifiers and serialized forms load, then save and reopen the target
  world. Vanilla world upgrading does not establish mod-owned compatibility.
- Keep source and expected fixtures separate and record each fixture's source
  version and purpose, following the
  [testing guidance](../../../../development/testing/README.md#fixtures-and-test-data).
