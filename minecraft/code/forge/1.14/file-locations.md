# File locations

Forge's 1.14 conventions page lists the resource locations used by a mod
project. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Conventions, Locations (read 2026-12-29).

Paths below are relative to `src/main/resources`:

| File or resource             | Location                                  |
| ---------------------------- | ----------------------------------------- |
| Forge mod metadata           | `META-INF/mods.toml`                      |
| Blockstate JSON              | `assets/<modid>/blockstates/`             |
| Block model JSON             | `assets/<modid>/models/block/`            |
| Item model JSON              | `assets/<modid>/models/item/`             |
| Language JSON                | `assets/<modid>/lang/<locale>.json`       |
| Recipe JSON                  | `data/<modid>/recipes/`                   |

See [Data packs and resources](data-packs.md) for the distinction between
`assets` and `data`, and [Localization](localization.md) for language files.