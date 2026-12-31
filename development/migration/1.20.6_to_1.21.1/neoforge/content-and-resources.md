# Content and resources

## Data and generated resources

- Update datapack paths affected by 1.21's plural-to-singular directory
  renames. Check tags, recipes, loot tables, advancements, structures,
  predicates, item modifiers, and functions in both source and generated
  resources.
- Review enchantment data as datapack registry content. Validate custom
  enchantment definitions, tags, effects, and references with the target
  game's data reload and logs.
- Regenerate project data with the selected MDK and compare output against
  the source build. Record generated path or identifier changes separately
  from Java mapping and API changes.

## Saved worlds and compatibility

- Test on copies of representative 1.20.6 worlds. Check modded blocks, items,
  entities, registries, capabilities, configuration, and mod-owned saved data
  after load, save, and reopen.
- Preserve registry IDs and serialized names where possible. If a data path,
  registry name, or serialized format changes, document the consequence and
  test the migration with fixtures.
- Keep baseline fixtures read-only. A successful startup or compile does not
  prove that data packs or existing saves remain compatible.
