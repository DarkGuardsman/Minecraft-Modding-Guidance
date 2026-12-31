# Project setup

Use the MDK for the exact Minecraft and NeoForge versions rather than
transplanting another loader's build scripts. The
[pinned NeoForge 1.20.2 MDK](../../../../references/neoforge-mdk-1.20.2.md)
is a verified example; its recorded values are not a requirement for every
future build.

## Prerequisites and workspace

- Use a 64-bit Java 17 JDK for Minecraft 1.20.2. The checked MDK configures
  Java toolchain 17.
- Import the matching MDK as a Gradle project. The checked 1.20.2 snapshot
  uses NeoGradle `7.0.116`, NeoForge `20.2.93`, and Mojang mappings with
  optional Parchment properties. Confirm the exact plugin, mappings, and
  dependency values in the MDK you selected.
- Keep versions and project metadata in the MDK's configuration files.
  The checked template stores Minecraft, NeoForge, mapping, mod ID, and other
  values in `gradle.properties`.

## Mod metadata and validation

- For this target, the checked MDK provides
  `src/main/resources/META-INF/mods.toml` and a required dependency on the
  loader mod ID `neoforge`. Preserve the mod's own mod ID so its registry and
  resource namespaces remain stable.
- Run the Gradle `build`, `runClient`, and `runServer` tasks supplied by the
  MDK. Also test a dedicated server and review the run logs before treating
  the workspace setup as complete.
- When changing target versions, mappings, or build plugins, re-check their
  compatibility against the exact MDK and NeoForge source rather than copying
  these 1.20.2 values forward.
