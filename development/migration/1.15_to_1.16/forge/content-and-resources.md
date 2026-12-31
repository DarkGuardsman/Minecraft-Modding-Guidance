# Content, resources, and saved data

The [porting primer](../../../../references/forge-porting-primer-1.15-to-1.16.md)
describes new data-driven world-generation and dimension resources, especially
for 1.16.2 and later. Check resource formats and serialized data in the target
project instead of assuming they are compatible because Java code compiles.

## Metadata and resources

- Review `mods.toml` for the required `license` field and check the mod ID,
  version, and dependency ranges for the selected target.
- Preserve registry names and resource identifiers where possible. If an
  identifier or serialized format must change, document the intended old-data
  behavior and test it with representative data.
- Review model JSON, blockstates, textures, recipes, tags, and localization.
  If the mod uses data generation, check the target MDK's data task and inspect
  generated client assets and server data. See the
  [Forge documentation reference](../../../../references/forge-documentation-1.16.md)
  for the 1.16 documentation pages on models and data generation.

## World-generation and dimension data

- For targets from 1.16.2 onward, inventory the mod's world-generation and
  dimension definitions and verify which ones must be represented as data-pack
  resources. Use the paths and formats documented or supplied by the exact
  target build; do not copy later-version examples without checking them.
- Validate data-pack loading and reload behavior, including biome, feature,
  structure, dimension, and dimension-type data that the mod uses. Test newly
  created worlds as well as existing worlds where the mod adds generation.

## Saved data

- Test copies of representative 1.15 worlds; do not use a player's only copy as
  a migration fixture. Include mod blocks and items, tile entities, capabilities,
  dimensions, and mod-owned world data that the mod relies on.
- Verify that old data loads as intended and that newly saved target-version
  data can be loaded again. Do not assume the game's world-version conversion
  automatically converts mod-owned data. Document unsupported conversions
  rather than assuming compatibility.
- Use independently prepared expected fixtures for serialized-data tests and
  record each fixture's source version and purpose, following the
  [testing guidance](../../../../development/testing/README.md#fixtures-and-test-data).
