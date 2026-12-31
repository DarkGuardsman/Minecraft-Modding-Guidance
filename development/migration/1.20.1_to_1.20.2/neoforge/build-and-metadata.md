# Build and metadata

## Establish the target workspace

- Start from the [NeoForge 1.20.2 MDK](../../../../references/neoforge-mdk-1.20.2.md)
  matching the chosen NeoForge build. Copy project source and resources into
  that workspace, then reapply project-specific build changes deliberately.
- The checked MDK snapshot uses NeoGradle `7.0.116`, Java toolchain 17, and
  NeoForge `20.2.93`. Confirm the values in the exact MDK you select; do not
  treat these historical example numbers as a recommendation for other
  Minecraft versions.
- Import the Gradle project and let it resolve the target Minecraft and
  NeoForge sources. Run the wrapper's `build`, `runClient`, and `runServer`
  tasks, then update CI and documented local setup to use the same toolchain.
- Recheck publishing, run configurations, data-generation tasks, access
  transformers, mixins, and third-party dependencies against the target MDK.
  The new NeoGradle build is not a drop-in ForgeGradle configuration.

## Update loader metadata without changing mod identity

- The checked 1.20.2 MDK uses
  `src/main/resources/META-INF/mods.toml`. Keep that filename for this target;
  do not apply metadata-file renames from later Minecraft versions.
- Set the required loader dependency to `neoforge` and update its version
  range to match the selected target. Keep the project's own `mod_id`, Java
  package root, registry names, and saved-data identifiers unless the project
  intentionally changes them and provides a compatibility plan.
- Do not replace every occurrence of `forge` with `neoforge`. NeoForge's 20.2
  announcement specifically says the `forge` tag namespace remains in use for
  this version; check each metadata, resource, and code occurrence by purpose.
- Recheck optional dependency declarations and integrations. A dependency
  published only for Forge is not made NeoForge-compatible by changing its
  declared mod ID.
