# MinecraftForge source 1.16.x

## Source

- Name: the MinecraftForge source repository, `MinecraftForge/MinecraftForge`.
- URL: <https://github.com/MinecraftForge/MinecraftForge>.
- Version: branch `1.16.x`, commit `b3426008d3c3a256fcfaf9d780682c45ab1d1fdb`.
  The `build.gradle` at this commit sets Minecraft `1.16.5`, official mappings
  version `1.16.5`, and MCP version `20210115.111550`. This is a branch commit,
  not a Forge release tag.

## How it was referenced

Cloned and inspected selected files at the pinned commit. For the
1.16.5-to-1.17.1 API comparison, also downloaded and inspected selected files
from the Forge `1.16.5-36.2.39` source artifact at
<https://maven.minecraftforge.net/net/minecraftforge/forge/1.16.5-36.2.39/forge-1.16.5-36.2.39-sources.jar>.
The comparison read its `CapabilityManager.java`, `ToolType.java`, and
`IForgeBlock.java`. The branch comparison read
`src/main/java/net/minecraftforge/fml/event/lifecycle/FMLCommonSetupEvent.java`,
`src/main/java/net/minecraftforge/fml/event/lifecycle/ParallelDispatchEvent.java`,
`src/main/java/net/minecraftforge/fml/DeferredWorkQueue.java`,
`src/main/java/net/minecraftforge/event/world/BiomeLoadingEvent.java`,
`src/main/java/net/minecraftforge/event/AddReloadListenerEvent.java`,
`src/main/java/net/minecraftforge/fml/javafmlmod/FMLJavaModLoadingContext.java`,
and `mdk/src/main/java/com/example/examplemod/ExampleMod.java`. The source was
not read in full. `net/minecraftforge/common/DimensionManager.java` is absent
from this source commit.

## When it was referenced

- 2026-12-31

## What it was used for

- [Forge API changes from 1.15.2 to 1.16.5](../development/migration/1.15_to_1.16/forge/api-changes.md)

## Corrections

None known.
