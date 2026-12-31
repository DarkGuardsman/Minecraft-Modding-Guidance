# Project setup

Use the MDK for the exact Minecraft and NeoForge versions rather than
transplanting another loader's build scripts. The
[pinned NeoForge 1.21.1 NeoGradle MDK](../../../../references/neoforge-mdk-1.21.1.md)
is a verified example, not a requirement for every 1.21.1 project. The official
documentation also lists a ModDevGradle MDK; choose one plugin and follow its
matching template and documentation.

## Prerequisites and workspace

- Use a 64-bit Java 21 JDK. The pinned MDK configures Java toolchain 21.
- The pinned template uses NeoForge `21.1.235`, NeoGradle Userdev `7.1.38`,
  and Gradle `9.2.1`; its optional Parchment mapping properties are also
  versioned. Confirm these values in the exact MDK you select rather than
  copying them to another patch build.
- Import the matching MDK as a Gradle project and let it resolve the game and
  loader sources. Keep the existing mapping set consistent across your source,
  generated resources, and build configuration.
- Preserve existing mod IDs, registry names, packages, and saved-data
  identifiers unless the project has an explicit compatibility plan for
  changing them.

## Metadata and validation

- The pinned 1.21.1 template uses
  `src/main/resources/META-INF/neoforge.mods.toml`. Its required loader
  dependency uses the mod ID `neoforge`; check the selected MDK's metadata
  and version ranges before publishing.
- Run the Gradle `build`, `runClient`, and `runServer` tasks supplied by the
  template. If the development server stops because its EULA has not been
  accepted, set `eula=true` in the generated server run directory and retry.
  Also test a dedicated server startup.
- When changing Minecraft, mappings, or the Gradle plugin, re-check the
  corresponding MDK and source instead of carrying these 1.21.1 values
  forward.
