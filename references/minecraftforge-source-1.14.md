# MinecraftForge source 1.14.x

## Source

- Name: the MinecraftForge source repository, `MinecraftForge/MinecraftForge`.
- URL: <https://github.com/MinecraftForge/MinecraftForge>
- Version: branch `1.14.x`, commit `2bfa53b05a1482255844807e52875d6c03dc48d0`
  (2026-05-23, "Update License headers"). `build.gradle` at that commit sets
  `MC_VERSION = '1.14.4'`. Verified with `git ls-remote --heads`, which lists
  the branch `1.14.x`.
- Maintained clone: a full clone of branch `1.14.x` is kept outside this
  repository at `../1.14/MinecraftForge` (relative to this repository's root),
  named after the `MinecraftForge/MinecraftForge` repository. Created on
  2026-12-28 at commit `2bfa53b`. It tracks `origin/1.14.x`. Update it with
  `git -C ../1.14/MinecraftForge pull` and record the new commit here.
- The documentation for the same version is cloned next to it; see
  [Forge documentation 1.14.x](forge-documentation-1.14.md).

## How it was referenced

Cloned and searched with `git grep` in the clone. Only the searches listed
under "What it was used for" were run. The source was not read in full.

On 2026-12-29, opened the matching-branch files named below after targeted
searches. The clone remained at commit
`2bfa53b05a1482255844807e52875d6c03dc48d0`.

On 2026-12-31, opened `src/main/java/net/minecraftforge/client/event/RenderWorldLastEvent.java`
to compare its constructor and accessors with the 1.15 source branch.

## When it was referenced

- 2026-12-28
- 2026-12-29
- 2026-12-31

## What it was used for

- Settling which mod event bus context class exists in 1.14.x. In the clone,
  `src/main/java/net/minecraftforge/fml/javafmlmod/FMLJavaModLoadingContext.java`
  defines `FMLJavaModLoadingContext`. The example mod
  (`mdk/src/main/java/com/example/examplemod/ExampleMod.java`) and
  `src/main/java/net/minecraftforge/common/ForgeMod.java` call
  `FMLJavaModLoadingContext.get().getModEventBus()`. `git grep -E 'class
FMLModLoadingContext'` finds no definition. The only use of the name
  `FMLModLoadingContext` is an import in
  `src/test/java/net/minecraftforge/debug/misc/EnumPlantTypeTest.java`.
- `net.minecraftforge.fml.ModLoadingContext` also exists
  (`src/main/java/net/minecraftforge/fml/ModLoadingContext.java`). It was not
  read further.
- Used by [Events and load stages on Forge 1.14](../minecraft/code/forge/1.14/events-and-load-stages.md).
- `src/main/java/net/minecraftforge/fml/network/NetworkEvent.java`: `Context.getSender()`
  is nullable and returns `ServerPlayerEntity`; `Context.enqueueWork(Runnable)`
  schedules or immediately runs work on the logical-side work queue. Used by
  [Networking with SimpleImpl on Forge 1.14](../minecraft/code/forge/1.14/networking.md).
- `src/main/java/net/minecraftforge/client/event/RenderWorldLastEvent.java`:
  the event constructor takes `WorldRenderer` and `float`; its accessors are
  `getContext()` and `getPartialTicks()`. Compared with the Forge 1.15 source in
  the [1.14-to-1.15 API comparison](../development/migration/1.14_to_1.15/forge/api-changes.md).
- `src/main/java/net/minecraftforge/client/model/generators/ModelProvider.java`
  declares `registerModels()`, and
  `src/main/java/net/minecraftforge/client/model/generators/BlockStateProvider.java`
  declares `registerStatesAndModels()`. Used by
  [Data generation on Forge 1.14](../minecraft/code/forge/1.14/data-generation.md).
- `src/main/java/net/minecraftforge/common/loot/LootModifierManager.java`
  reads the layered `forge:loot_modifiers/global_loot_modifiers.json` list;
  `GlobalLootModifierSerializer` and `ForgeRegistries.LOOT_MODIFIER_SERIALIZERS`
  are present, and `ForgeHooks` invokes loaded modifiers. Used by
  [Global loot modifiers on Forge 1.14](../minecraft/code/forge/1.14/global-loot-modifiers.md).

## Corrections

- 2026-12-28: `EnumPlantTypeTest.java` imports
  `net.minecraftforge.fml.javafmlmod.FMLModLoadingContext`, but no class with
  that name is defined in the clone. Unverified whether the test source set
  compiles; no build was run. This is a gap in the source, not a reason to use
  that name in mods.
- 2026-12-29: the Forge documentation's Networking, SimpleImpl sample uses
  `EntityPlayerMP`, but `NetworkEvent.Context.getSender()` in this source commit
  returns `ServerPlayerEntity` and is nullable. The matching Forge source also
  provides `enqueueWork`; it does not use the sample's
  `IThreadListener.addScheduledTask` call.
- 2026-12-29: the Forge documentation's Model Providers page says
  `ItemModelProvider` overrides `generateModels()`, but the matching source's
  `ModelProvider` declares `registerModels()`. `BlockStateProvider` declares
  `registerStatesAndModels()`. This source conflict is also recorded in the
  [Forge documentation reference](forge-documentation-1.14.md).
