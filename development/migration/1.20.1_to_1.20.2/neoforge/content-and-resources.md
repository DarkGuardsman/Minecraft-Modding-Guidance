# Content and resources

## Data and resource packs

- Minecraft 1.20.2 release notes set the data-pack and resource-pack format
  version to 18. Check `pack.mcmeta`, generated resources, and test fixtures
  against the target format; do not infer compatibility from a successful
  Java compile.
- Review recipes, loot tables, advancements, tags, functions, and data
  generation using the target game's logs and reload behavior. The 1.20.2
  release includes data-pack and networking changes; consult the
  [Minecraft release notes](../../../../references/minecraft-java-1.20.2-release-notes.md)
  for the version-specific list.
- Preserve the `forge` tag namespace where the target expects it. NeoForge's
  initial 20.2 announcement called out that this namespace was not changed
  along with the loader mod ID.
- Compare generated-resource output before and after the port. Record any
  identifier change separately from a build or mapping change.

## Saved data and worlds

- Back up representative 1.20.1 worlds and test copies only. Verify each
  mod-owned block, item, entity, capability, configuration, and saved-data
  record after loading, saving, and reopening it in NeoForge 1.20.2.
- Keep registry names and serialized identifiers stable where possible. If
  an identifier or serialized format must change, document the consequence
  and test the project's data migration against saved fixtures.
- Do not treat the loader change as a guarantee of world compatibility.
  Verify removed dependencies and content explicitly before opening a world.
