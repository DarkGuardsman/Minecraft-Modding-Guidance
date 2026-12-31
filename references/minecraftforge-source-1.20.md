# MinecraftForge source 1.20.1

## Source

- Name: the MinecraftForge source artifact, `net.minecraftforge:forge`.
- URL: <https://maven.minecraftforge.net/net/minecraftforge/forge/1.20.1-47.4.0/forge-1.20.1-47.4.0-sources.jar>.
- Version: Forge `1.20.1-47.4.0`, targeting Minecraft 1.20.1. This is a
  versioned release source artifact, not a source-repository commit.
- Source repository: <https://github.com/MinecraftForge/MinecraftForge>.

## How it was referenced

- Downloaded the source artifact from the Forge Maven repository and inspected
  selected files on 2026-12-31: `net/minecraftforge/common/capabilities/ForgeCapabilities.java`,
  `net/minecraftforge/network/simple/SimpleChannel.java`,
  `net/minecraftforge/common/extensions/IForgeItem.java`,
  `net/minecraftforge/event/BuildCreativeModeTabContentsEvent.java`,
  `net/minecraftforge/event/level/SaplingGrowTreeEvent.java`,
  `net/minecraftforge/event/ForgeEventFactory.java`, and
  `net/minecraftforge/client/gui/ScreenUtils.java`. The source was not read in
  full.
- Checked that the legacy capability-holder classes
  `CapabilityEnergy`, `CapabilityFluidHandler`, and `CapabilityItemHandler`
  are absent from this artifact; they are present and deprecated in the
  pinned [Forge 1.19.2 source artifact](minecraftforge-source-1.19.md).
- Checked that `BlockGrowFeatureEvent` is absent, that
  `ForgeEventFactory.blockGrowFeature` posts `SaplingGrowTreeEvent`, and that
  the target's `AbstractTreeGrower`, `FungusBlock`, and `MushroomBlock` patches
  call the helper.
- The artifact does not contain the vanilla Minecraft source classes; vanilla
  signatures and behavior are not inferred from this Forge-only comparison.

## When it was referenced

- 2026-12-31

## What it was used for

- [API changes from 1.19.2 to 1.20.1](../development/migration/1.19_to_1.20/forge/api-changes.md)
- [Code and runtime changes](../development/migration/1.19_to_1.20/forge/code-and-runtime.md)

## Corrections

- 2026-12-31: `SimpleChannel.MessageBuilder` Javadoc links to
  `#consumer(ToBooleanBiFunction)`, but the pinned 1.20.1 class declares no
  `consumer` overload. The corresponding overloads exist in the compared
  1.19.2 artifact and are deprecated for removal there; treat the 1.20.1
  Javadoc link as stale, not as evidence that the method remains available.
  See the [Forge 1.19.2 source reference](minecraftforge-source-1.19.md).
