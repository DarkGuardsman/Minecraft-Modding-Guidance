# Forge documentation 1.14.x

## Source

- Name: the official MinecraftForge documentation, version `1.14.x`.
- URL: <https://docs.minecraftforge.net/en/1.14.x/>
- Version: the `1.14.x` documentation branch. The pages show no commit or date.
  Unknown which Forge build the text was last checked against.
- Source repository of the documentation: <https://github.com/MinecraftForge/Documentation>
  (not read).

## How it was referenced

Read online. The pages listed below were read. Some page text was cut off in
the fetch output, so only the visible text was relied on.

- `gettingstarted/` (Getting Started)
- `gettingstarted/structuring/` (Structuring Your Mod)
- `concepts/sides/` (Sides)
- `concepts/registries/` (Registries)
- `events/intro/` (Events)
- `conventions/loadstages/` (Loading Stages)
- `datastorage/capabilities/` (Capabilities)
- `networking/simpleimpl/` (Networking, SimpleImpl; the first request returned
  HTTP 429, a retry on the same day succeeded)

Pages that exist in the navigation but were not read: Forge Update Checker,
Debug Profiler, Resources, Data, Internationalization, Blocks, Animation API,
Tile Entities, Items, Models, Rendering, Data Generation, Networking, World
Saved Data, Recipes, Tags, Effects, Conventions (Versioning, Locations),
Access Transformers, and Porting from 1.12 to 1.13/1.14. Requests for
`datagen/intro/`, `utilities/tags/`, `tileentities/tileentity/` and
`concepts/resources/` returned HTTP 429 on 2026-12-28 and were not retried.

## When it was referenced

- 2026-12-28

## What it was used for

- [Project structure on Forge 1.14](../minecraft/forge/1.14/project-structure.md)
- [Sides on Forge 1.14](../minecraft/forge/1.14/sides.md)
- [Registering content on Forge 1.14](../minecraft/forge/1.14/registering-content.md)
- [Events and load stages on Forge 1.14](../minecraft/forge/1.14/events-and-load-stages.md)
- [Capabilities on Forge 1.14](../minecraft/forge/1.14/capabilities.md)
- [Networking with SimpleImpl on Forge 1.14](../minecraft/forge/1.14/networking.md)
- [Forge 1.14 coverage gaps](../minecraft/forge/1.14/coverage-gaps.md)

## Corrections

- 2026-12-28: the Capabilities page uses `EnumFacing` and `NBTBase` in its code
  samples and mentions `EntityPlayer`. Those are names from Minecraft 1.12
  mappings. Other pages of the same documentation set use 1.14 names such as
  `TileEntity`, `RegistryEvent.Register` and `FMLCommonSetupEvent`. Verified by
  reading the pages only. Needs confirmation against the Forge 1.14 source
  (class names for the facing enum and the tag base class in the project's
  mappings). The pages here therefore describe the capability concepts and do
  not copy the code samples.
- 2026-12-28: the Networking, SimpleImpl page uses `EntityPlayerMP` and refers
  to `IThreadListener.addScheduledTask`, which are 1.12 names, while its
  `SimpleChannel` and `NetworkEvent.Context` API belongs to the newer
  networking system. Verified by reading the page only. Needs confirmation
  against the Forge 1.14 source.
- 2026-12-28: the Loading Stages page uses `FMLModLoadingContext` and the
  Events page uses `FMLJavaModLoadingContext` for the mod event bus. Needs
  confirmation which class exists in the Forge 1.14 source.
- 2026-12-28: the Getting Started page lists steps for Eclipse that end with
  "For Eclipse, run the" and no further text in the fetched output. Treat the
  step as incomplete in the source.
