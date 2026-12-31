# Forge documentation 1.16.x

## Source

- Name: the official MinecraftForge documentation, version `1.16.x`.
- URL: <https://docs.minecraftforge.net/en/1.16.x/>.
- Version: the `1.16.x` documentation branch; the pages do not identify a
  specific Forge build.
- Documentation source repository: <https://github.com/MinecraftForge/Documentation>.
  Branch `1.16.x`, commit `c63fe4fe4164b521926377726815c8ca8dc0cf63`, checked
  through the Git remote on 2026-12-31.

## How it was referenced

- Read online on 2026-12-31: `legacy/porting/`, `gettingstarted/`,
  `gettingstarted/structuring/`, `concepts/registries/`, `models/introduction/`,
  `datagen/intro/`, `datastorage/worldsaveddata/`, `events/intro/`, and
  `concepts/lifecycle/`.
- Used for destination-side context, not as proof that an API's behavior is
  identical across every Forge 1.16 build.

## When it was referenced

- 2026-12-31

## What it was used for

- [Minecraft 1.15 to 1.16 migration route](../development/migration/1.15_to_1.16/README.md)
- [Forge migration checklist](../development/migration/1.15_to_1.16/forge/README.md)
- [Preparation and build](../development/migration/1.15_to_1.16/forge/preparation.md)
- [Content, resources, and saved data](../development/migration/1.15_to_1.16/forge/content-and-resources.md)
- [API changes with source evidence](../development/migration/1.15_to_1.16/forge/api-changes.md)
- [Mojang mappings (Minecraft code)](../terms/minecraft-code/mojang-mappings.md)

## Corrections

- 2026-12-31: the `concepts/lifecycle/` example calls
  `FMLModLoadingContext.get().getModEventBus()`. The pinned Forge 1.16 source
  branch's MDK example imports and calls
  `FMLJavaModLoadingContext.get().getModEventBus()` instead. The examples
  conflict; the source-specific comparison is recorded in the
  [1.15-to-1.16 API changes page](../development/migration/1.15_to_1.16/forge/api-changes.md).
  On 2026-12-31, the maintainer chose to leave this discrepancy unresolved:
  preserve both examples and require checking the exact target MDK rather than
  treating either name as universal guidance.
