# Content, resources, and old-world data

The [porting primer](../../../../references/forge-porting-primer-1.12-to-1.14.md)
identifies changes to metadata, tags, recipes, resource locations, and data-pack
files. Use the linked Forge 1.14 pages for destination behavior.

## Rework content variants and groups

- Find code and data that use item or block metadata to select variants. The
  primer describes the 1.13/1.14 flattening as removing metadata-based content
  variants. Decide which old variants become separate registered entries and
  which are represented by block-state properties; then update all dependent
  recipes, models, loot, and saved-data handling. See
  [blocks and items](../../../../minecraft/code/forge/1.14/blocks-and-items.md)
  and [registering content](../../../../minecraft/code/forge/1.14/registering-content.md).
- Audit uses of the 1.12 [Ore Dictionary](../../../../terms/minecraft-code/ore-dictionary.md).
  Replace shared item-group behavior with 1.14 tags where the semantics match;
  check both the tag contents and each recipe or code query. See
  [tags](../../../../minecraft/code/forge/1.14/tags.md) and
  [recipes](../../../../minecraft/code/forge/1.14/recipes.md).
- Register a `BlockItem` explicitly when a registered block should also be
  obtainable as an inventory item. The 1.14 block and item registries are
  separate; see [blocks and items](../../../../minecraft/code/forge/1.14/blocks-and-items.md).

## Move and validate resource files

- Convert language files to JSON under `assets/<namespace>/lang/` and check
  model, blockstate, and texture paths against the target layout. See
  [localization](../../../../minecraft/code/forge/1.14/localization.md),
  [file locations](../../../../minecraft/code/forge/1.14/file-locations.md),
  and [models](../../../../minecraft/code/forge/1.14/models.md).
- Put recipes, tags, loot tables, and other gameplay data under the `data/`
  resource domain where 1.14 expects data-pack resources. Convert old recipe
  definitions to the target recipe JSON format and test that each recipe loads.
  See [data packs and resources](../../../../minecraft/code/forge/1.14/data-packs.md),
  [recipes](../../../../minecraft/code/forge/1.14/recipes.md), and
  [global loot modifiers](../../../../minecraft/code/forge/1.14/global-loot-modifiers.md).
- Search resource and registry-name strings for uppercase characters or other
  characters rejected by the target `ResourceLocation` parser. The primer warns
  that values accepted by older versions may now fail; verify the exact allowed
  characters against the target build before applying bulk edits.

## Check old-world compatibility

Keep registry names, block/item variants, and serialized data stable where
possible. The repository's general setup guidance treats registry names and
saved-data layouts as compatibility-sensitive and recommends representative
old-data fixtures. The primer leaves automatic conversion for mod-owned world
data unresolved, so do not promise that existing 1.12.2 worlds convert without
testing. Test copies of representative old worlds and saved-data fixtures
against the exact target build; document any data that is unsupported or needs
a separate conversion. See [persisted data](../../../../minecraft/code/project-setup.md#persisted-data)
and [testing fixtures](../../../../development/testing/README.md#fixtures-and-test-data).
