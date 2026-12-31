# Content and resources

## Datapacks and generated output

- At 1.21.2, migrate recipes and custom recipe data to the target recipe
  registry format. Validate recipes with a data reload and in-game crafting.
- At 1.21.4, regenerate client assets and server data through their separate
  data-generation events and Gradle run types.
- At 1.21.5, review model definitions and custom model code against the model
  rework. At 1.21.11, review baked-quad access and model `light_emission` data.
- Through 26.3, compare tags, loot, recipes, world-generation data, and other
  pack files against every primer in the route. Validate renamed or removed
  tags, including the 26.3 changes called out in [API changes](api-changes.md).
- Regenerate project data with the selected MDK. Compare output paths,
  identifiers, and JSON content with the source version; keep generated-file
  changes separate from Java mapping and API changes.

## Saved worlds and compatibility

- Test on copies of representative 1.21.1 worlds. Check modded blocks, items,
  entities, registries, capabilities, configuration, and mod-owned saved data
  after load, save, and reopen at each supported target stage.
- Preserve registry IDs and serialized names where possible. If a data path,
  registry name, recipe format, or serialized representation changes, record
  the consequence and test it with fixtures.
- A successful startup, compile, or new-world test does not establish that
  existing saves remain compatible. Keep baseline fixtures read-only.
