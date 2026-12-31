# Minecraft 1.14.4 client source and language file

## Source

- Name: the Minecraft 1.14.4 client, as decompiled and patched by
  ForgeGradle for Forge `28.2.26` with MCP mappings `snapshot_20200119-1.14.4`,
  and the client's English language file `assets/minecraft/lang/en_us.json`.
- URL: none. Both are read from a local ForgeGradle cache and are not
  redistributed. The files are
  `forge-1.14.4-28.2.26_mapped_snapshot_20200119-1.14.4-sources.jar` and
  `client-extra.jar`.
- Version: Minecraft `1.14.4`. Class and method names depend on the mapping set.

## How it was referenced

The GUI, container, and Forge client GUI classes, plus related block, tile
entity, entity, settings, and input classes, were read from the sources jar.
Button and title text was looked up by translation key in `en_us.json`.
Screenshots on the UI pages were captured from a Forge development client through
a test harness.

The furnace-style menu slot mapping and behavior were checked in
`AbstractFurnaceContainer`, `FurnaceFuelSlot`, `FurnaceResultSlot`, and
`AbstractFurnaceTileEntity` in the mapped sources JAR.

## When it was referenced

- 2026-12-30
- 2026-12-31

## What it was used for

- [Game user interface](../minecraft/game/ui/README.md)
- [UI code on Forge 1.14](../minecraft/code/forge/1.14/ui/README.md)
- [Container classes on Forge 1.14](../minecraft/code/forge/1.14/ui/container-classes.md)

## Corrections

None known.
