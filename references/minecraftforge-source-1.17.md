# MinecraftForge source 1.17.1

## Source

- Name: the MinecraftForge source artifact, `net.minecraftforge:forge`.
- URL: <https://maven.minecraftforge.net/net/minecraftforge/forge/1.17.1-37.1.1/forge-1.17.1-37.1.1-sources.jar>.
- Version: Forge `1.17.1-37.1.1`, targeting Minecraft 1.17.1. This is a
  versioned release source artifact, not a source-repository commit.
- Source repository: <https://github.com/MinecraftForge/MinecraftForge>.

## How it was referenced

Downloaded the source artifact from the Forge Maven repository and inspected
selected files. The comparison read
`net/minecraftforge/common/capabilities/CapabilityManager.java`,
`Capability.java`, `CapabilityToken.java`, and `RegisterCapabilitiesEvent.java`;
`net/minecraftforge/common/extensions/IForgeBlock.java`;
`net/minecraftforge/common/ToolAction.java`, `ForgeTier.java`, and
`TierSortingRegistry.java`; and `net/minecraftforge/client/gui/OverlayRegistry.java`.
The source was not read in full.

For the 1.17.1-to-1.18.2 comparison, also downloaded and inspected
`net/minecraftforge/common/extensions/IForgeContainerType.java`,
`IForgeBlockEntity.java`, `net/minecraftforge/client/event/RenderWorldLastEvent.java`,
and `RenderTooltipEvent.java` in the same pinned `1.17.1-37.1.1` source
artifact on 2026-12-31.

## When it was referenced

- 2026-12-31

## What it was used for

- [Forge API changes from 1.16.5 to 1.17.1](../development/migration/1.16_to_1.17/forge/api-changes.md)
- [Forge API changes from 1.17.1 to 1.18.2](../development/migration/1.17_to_1.18/forge/api-changes.md)
- [Capability token (Minecraft code)](../terms/minecraft-code/capability-token.md)
- [Tool action (Minecraft code)](../terms/minecraft-code/tool-action.md)

## Corrections

None known.
