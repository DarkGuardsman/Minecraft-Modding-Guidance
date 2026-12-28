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

## When it was referenced

- 2026-12-28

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
- Used by [Events and load stages on Forge 1.14](../minecraft/forge/1.14/events-and-load-stages.md).

## Corrections

- 2026-12-28: `EnumPlantTypeTest.java` imports
  `net.minecraftforge.fml.javafmlmod.FMLModLoadingContext`, but no class with
  that name is defined in the clone. Unverified whether the test source set
  compiles; no build was run. This is a gap in the source, not a reason to use
  that name in mods.
