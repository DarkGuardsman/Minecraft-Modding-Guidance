# Forge documentation 1.14.x

## Source

- Name: the official MinecraftForge documentation, version `1.14.x`.
- URL: <https://docs.minecraftforge.net/en/1.14.x/>
- Version: the `1.14.x` documentation branch. The pages show no commit or date.
  Unknown which Forge build the text was last checked against.
- Source repository of the documentation: <https://github.com/MinecraftForge/Documentation>
  (README read on 2026-12-28). Branch `1.14.x`, commit
  `210c0cde20f510b921f36c17d9525f92a2b7a04d` (2023-11-17, "Add build file to
  conform with requirements"). Verified with `git ls-remote --heads`, which also
  lists branches `1.12.x`, `1.13.x`, `1.15.x` to `1.21.x`, `FG/5.x` and
  `FG/6.x`.
- Maintained clone: a full clone of branch `1.14.x` is kept outside this
  repository at `../1.14/MinecraftForge-Documentation` (relative to this
  repository's root), named after the `MinecraftForge/Documentation` repository.
  Created on 2026-12-28 at commit `210c0cd`. Update it with
  `git -C ../1.14/MinecraftForge-Documentation pull` and record the new commit
  here.
- Reading the pages from the repository: clone with
  `git clone --depth 1 --branch 1.14.x <repository URL>`. Each page is a
  Markdown file under `docs/`, for example `docs/concepts/registries.md` for the
  Registries page. The site URL path matches the file path without `.md`. This
  avoids the HTTP 429 responses the website returned.
- Pages present in the `1.14.x` branch that were listed as unread below, which
  can now be read from the clone: `blocks/blocks.md`, `blocks/interaction.md`,
  `blocks/states.md`, `items/items.md`, `items/globallootmodifiers.md`,
  `tileentities/tileentity.md`, `tileentities/tesr.md`, `datagen/intro.md`,
  `datagen/modelproviders.md`, `concepts/resources.md`, `concepts/data.md`,
  `concepts/internationalization.md`, `utilities/tags.md`,
  `utilities/recipes.md`, `datastorage/worldsaveddata.md`, `models/`,
  `effects/`, `rendering/ister.md`, `advanced/accesstransformers.md`,
  `networking/overview.md` and `networking/entities.md`. The clone listing shows
  no page for configuration, commands, fluids or world generation.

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

- 2026-12-28: the 1.12-era names noted below are present in the `1.14.x`
  branch Markdown at commit `210c0cd`, so they are errors in the source and not
  a fetch artifact. Verified by searching the cloned `docs/` folder:
  `EnumFacing` and `NBTBase` in `datastorage/capabilities.md`; `EntityPlayerMP`
  and `IThreadListener.addScheduledTask` in `networking/simpleimpl.md`;
  `EnumFacing` also in `animation/implementing.md` and
  `models/advanced/ibakedmodel.md`. The mod-bus conflict is also in the source:
  `conventions/loadstages.md` uses `FMLModLoadingContext`, while
  `events/intro.md` and `concepts/registries.md` use
  `FMLJavaModLoadingContext`. The documentation repository cannot settle which
  class exists. The Forge source settles it, see the next entry.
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
  Events page uses `FMLJavaModLoadingContext` for the mod event bus. In the
  Forge source, branch `1.14.x`, commit `2bfa53b`, only
  `FMLJavaModLoadingContext` is defined. The Loading Stages page is wrong on
  this point. Verified with `git grep` in the clone; see
  [MinecraftForge source 1.14.x](minecraftforge-source-1.14.md).
- 2026-12-28: the Getting Started page lists steps for Eclipse that end with
  "For Eclipse, run the" and no further text in the fetched output. Treat the
  step as incomplete in the source.
