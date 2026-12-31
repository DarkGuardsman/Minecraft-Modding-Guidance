# Content, resources, and saved data

The [porting primer](../../../../references/forge-porting-primer-1.14-to-1.15.md)
focuses on rendering rather than listing broad content or data-format changes.
Check resources and serialized data in the target project instead of assuming
they are compatible because their Java code compiles.

## Content and resources

- Preserve registry names and resource identifiers where possible. If an
  identifier or serialized format must change, document the intended old-data
  behavior and test it with representative data.
- Review model JSON, custom loader declarations, blockstates, textures, and
  resource paths in-game. The [Forge 1.15 model documentation](../../../../references/forge-documentation-1.15.md)
  describes the model system's use of resource locations; the migration-specific
  model-loader differences are summarized in [code and runtime](code-and-runtime.md).
- If the mod uses data generation, check the target MDK's data task and inspect
  generated client assets and server data. The Forge 1.15 documentation
  describes generated assets such as models, blockstates, and language files,
  and server data such as recipes, advancements, and tags.

## Saved data

- Test copies of representative 1.14 worlds; do not use a player's only copy as
  a migration fixture. Include mod blocks and items, tile-entity data,
  capabilities, configuration, and mod-owned world data that the mod relies on.
- Verify both directions needed by the mod: old saved data loads as intended,
  and newly saved target-version data can be loaded again. If data cannot be
  converted, document that limitation rather than assuming automatic
  compatibility.
- Use independently prepared expected fixtures for serialized-data tests and
  record each fixture's source version and purpose, following the
  [testing guidance](../../../../development/testing/README.md#fixtures-and-test-data).
