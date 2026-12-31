# Preparation

## Preserve the source baseline

- Keep the working 1.21.1 branch intact. Create a separate branch or worktree
  for the port and retain the source build and representative save fixtures.
- Record the exact NeoForge, Minecraft, Java, Gradle wrapper, build-plugin,
  mappings, dependency, and run-configuration versions.
- Build and test the source version on a development client and dedicated
  server. Preserve logs, generated data, and test results for comparison.
- Inventory Minecraft and NeoForge imports, overridden methods, events,
  registries, capabilities, networking, data generation, rendering, mixins,
  access transformers, and integrations.

## Choose the migration strategy

- Use the [version-by-version API checkpoints](api-changes.md) whether the
  project migrates one release at a time or directly to 26.3.
- For a staged port, compile and test after each target transition; keep each
  stage's exact source and target build recorded.
- For a direct port, review every checkpoint and compare source and target
  Minecraft/NeoForge sources. An import or mapping change alone does not prove
  the behavior or signature stayed the same.
- Start from the exact 26.3 MDK when targeting 26.3. Re-check Java, Gradle,
  ModDevGradle or NeoGradle, mappings, and dependency compatibility there;
  version examples in older announcements are not current prescriptions.
