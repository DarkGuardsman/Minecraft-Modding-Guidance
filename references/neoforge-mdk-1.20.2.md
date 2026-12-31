# NeoForge Mod Developer Kit for Minecraft 1.20.2

## Source

- Name: the NeoForge 1.20.2 NeoGradle Mod Developer Kit mirror.
- URL: <https://github.com/NeoForgeMDKs/MDK-1.20.2-NeoGradle/tree/4a110f25aac85237a8a62c35ef3196598c097ea1>.
- Version: commit `4a110f25aac85237a8a62c35ef3196598c097ea1`, which sets
  NeoForge `20.2.93`.

## How it was referenced

- Read `build.gradle`, `gradle.properties`, the README, and
  `src/main/resources/META-INF/mods.toml` at the recorded commit on
  2026-12-31.
- The checked snapshot configures Java toolchain 17, NeoGradle `7.0.116`,
  Minecraft `1.20.2`, and NeoForge `20.2.93`. It uses `mods.toml` and declares
  a required loader dependency on `neoforge`.

## When it was referenced

- 2026-12-31

## What it was used for

- [NeoForge 1.20.2 setup](../minecraft/code/neoforge/1.20.2/project-setup.md)
- [Build and metadata migration](../development/migration/1.20.1_to_1.20.2/neoforge/build-and-metadata.md)
- [Migration preparation](../development/migration/1.20.1_to_1.20.2/neoforge/preparation.md)

## Corrections

None known. The MDK is a version-specific template; verify its values when
choosing a different NeoForge build.
