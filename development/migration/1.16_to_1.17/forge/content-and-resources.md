# Content, resources, and saved data

The 1.17 porting primer identifies changes to data-driven content and the tool
system. Check resources and serialized data in the target project instead of
assuming they remain compatible because Java code compiles.

## Metadata and generated resources

- Check `mods.toml` mod IDs, dependency ranges, versions, and license. The
  license field was already required in Forge 1.16 documentation; do not treat
  it as a new 1.17 requirement.
- Review blockstates, models, textures, recipes, loot tables, tags, and
  localization. Update resource identifiers only when needed and document
  their impact on old data.
- For the new tool and tier system, inspect block mining tags, custom tier
  ordering resources, and data-generation output against the selected target.
  Keep generated files reproducible and review the diff.
- Check the target MDK's data-generation setup and run the project's data tasks
  when it uses generated resources.

## World and saved data

- Test copies of representative 1.16.5 worlds; do not use a player's only copy
  as a migration fixture. Include mod blocks and items, block entities,
  capabilities, dimensions, and mod-owned world data that the mod relies on.
- Verify old identifiers and serialized forms load as intended, then save and
  reopen the target world. Do not assume the game's world conversion migrates
  mod-owned capability or block-entity data.
- For mods that add world generation, create a fresh target world and test
  generation separately from loading an existing world.
- Keep source and expected fixtures separate, and record each fixture's
  version and purpose, following the
  [testing guidance](../../../../development/testing/README.md#fixtures-and-test-data).
