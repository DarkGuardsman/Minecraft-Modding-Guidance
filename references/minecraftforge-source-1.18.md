# MinecraftForge source 1.18.2

## Source

- Name: the MinecraftForge source artifact, `net.minecraftforge:forge`.
- URL: <https://maven.minecraftforge.net/net/minecraftforge/forge/1.18.2-40.2.21/forge-1.18.2-40.2.21-sources.jar>.
- Version: Forge `1.18.2-40.2.21`, targeting Minecraft 1.18.2. This is a
  versioned release source artifact, not a source-repository commit.
- Source repository: <https://github.com/MinecraftForge/MinecraftForge>.

## How it was referenced

- Downloaded the source artifact from the Forge Maven repository and inspected
  selected files on 2026-12-31. The comparison read
  `net/minecraftforge/common/extensions/IForgeMenuType.java` and
  `IForgeBlockEntity.java`; `net/minecraftforge/client/event/RenderTooltipEvent.java`,
  `RenderLevelLastEvent.java`, and `RenderLevelStageEvent.java`. The source was
  not read in full.
- Re-read selected files for the 1.18.2-to-1.19.2 comparison on 2026-12-31:
  `net/minecraftforge/event/world/BiomeLoadingEvent.java`,
  `net/minecraftforge/event/RegistryEvent.java`,
  `net/minecraftforge/client/event/ClientChatEvent.java`,
  `ClientChatReceivedEvent.java`, and `net/minecraftforge/event/ServerChatEvent.java`.
- Vanilla block-entity save method guidance was checked in the versioned Forge
  documentation; this Forge source artifact does not provide the vanilla
  `BlockEntity` source file.

## When it was referenced

- 2026-12-31
- 2026-12-31 (1.18.2-to-1.19.2 comparison)

## What it was used for

- [Forge API changes from 1.17.1 to 1.18.2](../development/migration/1.17_to_1.18/forge/api-changes.md)
- [Forge API changes from 1.18.2 to 1.19.2](../development/migration/1.18_to_1.19/forge/api-changes.md)
- [Code and runtime changes](../development/migration/1.17_to_1.18/forge/code-and-runtime.md)
- [Code and runtime changes](../development/migration/1.18_to_1.19/forge/code-and-runtime.md)

## Corrections

None known.
