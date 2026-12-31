# MinecraftForge source 1.19.2

## Source

- Name: the MinecraftForge source artifact, `net.minecraftforge:forge`.
- URL: <https://maven.minecraftforge.net/net/minecraftforge/forge/1.19.2-43.4.0/forge-1.19.2-43.4.0-sources.jar>.
- Version: Forge `1.19.2-43.4.0`, targeting Minecraft 1.19.2. This is a
  versioned release source artifact, not a source-repository commit.
- Source repository: <https://github.com/MinecraftForge/MinecraftForge>.

## How it was referenced

- Downloaded the source artifact from the Forge Maven repository and inspected
  selected files on 2026-12-31: `net/minecraftforge/common/world/BiomeModifier.java`,
  `ForgeBiomeModifiers.java`, `net/minecraftforge/registries/RegisterEvent.java`,
  `ForgeRegistries.java`, `net/minecraftforge/client/event/ClientChatEvent.java`,
  `ClientChatReceivedEvent.java`, and `net/minecraftforge/event/ServerChatEvent.java`.
  The source was not read in full.
- Checked that `net/minecraftforge/event/RegistryEvent.java` and
  `net/minecraftforge/event/world/BiomeLoadingEvent.java` are absent from this
  target artifact; the corresponding 1.18.2 declarations are recorded in the
  [Forge 1.18 source reference](minecraftforge-source-1.18.md).
- Re-read selected files for the 1.19.2-to-1.20.1 comparison on 2026-12-31:
  `ForgeCapabilities.java`, `net/minecraftforge/energy/CapabilityEnergy.java`,
  `net/minecraftforge/fluids/capability/CapabilityFluidHandler.java`,
  `net/minecraftforge/items/CapabilityItemHandler.java`,
  `net/minecraftforge/network/simple/SimpleChannel.java`, and
  `net/minecraftforge/common/extensions/IForgeItem.java`. Checked the legacy
  capability fields' deprecation/replacements, packet-consumer methods, and
  `IForgeItem#onUsingTick`.
- The artifact does not contain the vanilla Minecraft source classes; vanilla
  behavior and API changes are not inferred from this Forge-only comparison.

## When it was referenced

- 2026-12-31
- 2026-12-31 (1.19.2-to-1.20.1 comparison)

## What it was used for

- [Forge API changes from 1.18.2 to 1.19.2](../development/migration/1.18_to_1.19/forge/api-changes.md)
- [API changes from 1.19.2 to 1.20.1](../development/migration/1.19_to_1.20/forge/api-changes.md)
- [Code and runtime changes](../development/migration/1.18_to_1.19/forge/code-and-runtime.md)
- [Biome modifier (Minecraft code)](../terms/minecraft-code/biome-modifier.md)

## Corrections

None known.
