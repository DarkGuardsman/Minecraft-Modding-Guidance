# Forge documentation 1.18.x

## Source

- Name: the official MinecraftForge documentation, version `1.18.x`.
- URL: <https://docs.minecraftforge.net/en/1.18.x/>.
- Version: the `1.18.x` documentation branch; the pages do not identify a
  specific Forge build.
- Documentation source repository: <https://github.com/MinecraftForge/Documentation>.
  Branch `1.18.x`, commit `0bfee43250cdb272e97e5f7524570b156304644a`, checked
  through the Git remote on 2026-12-31.

## How it was referenced

- Read online on 2026-12-31: `legacy/porting/`, `gettingstarted/`,
  `gettingstarted/structuring/`, `blockentities/`, `concepts/events/`,
  `concepts/lifecycle/`, `datastorage/capabilities/`, and `datagen/`.
- Used for destination-side documentation, not as proof that an API's
  behavior is identical across every Forge 1.18 build.

## When it was referenced

- 2026-12-31

## What it was used for

- [Minecraft 1.17 to 1.18 migration route](../development/migration/1.17_to_1.18/README.md)
- [Forge migration checklist](../development/migration/1.17_to_1.18/forge/README.md)
- [Preparation and build](../development/migration/1.17_to_1.18/forge/preparation.md)
- [API changes with source evidence](../development/migration/1.17_to_1.18/forge/api-changes.md)
- [Code and runtime changes](../development/migration/1.17_to_1.18/forge/code-and-runtime.md)
- [Content, resources, and saved data](../development/migration/1.17_to_1.18/forge/content-and-resources.md)
- [Migration verification](../development/migration/1.17_to_1.18/forge/verification.md)

## Corrections

- 2026-12-31: The example in `concepts/events/` uses `RenderLevelLastEvent`.
  The pinned Forge `1.18.2-40.2.21` source marks that event deprecated for
  removal and its Javadoc directs users to `RenderLevelStageEvent` instead.
  See the [Forge 1.18.2 source reference](minecraftforge-source-1.18.md) and
  its `RenderLevelLastEvent.java` entry. The documentation branch does not
  identify a specific Forge build, so check the source for the selected target.
