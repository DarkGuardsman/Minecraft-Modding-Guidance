# Preparation

## Preserve the source baseline

- Keep the working 1.20.6 branch intact and create a separate porting branch
  or worktree.
- Record the exact Minecraft and NeoForge versions, mappings, Java toolchain,
  Gradle wrapper, build plugin, dependencies, and run configurations.
- Build and test the source version on a development client and dedicated
  server. Preserve logs, generated resources, and representative save/config
  fixtures for comparison.
- Inventory the project's Minecraft and NeoForge imports, overridden
  methods, event listeners, registries, capabilities, networking, data
  generation, access transformers, mixins, and third-party integrations.

## Select and inspect the target

- Select an exact NeoForge build for Minecraft 1.21.1 and start from its
  matching MDK. The [pinned 1.21.1 NeoGradle MDK](../../../../references/neoforge-mdk-1.21.1.md)
  is an example using NeoForge `21.1.235`, not a recommendation for every
  project or patch build.
- Read the [1.20.6-to-1.21 primer](../../../../references/neoforge-migration-primers-1.21.md)
  and the [1.21-to-1.21.1 primer](../../../../references/neoforge-migration-primers-1.21.md).
  Both are high-level vanilla migration references; the latter does not
  replace the former.
- Review NeoForge changes separately using the
  [21.0 release announcement](../../../../references/neoforge-21.0-release.md)
  and exact target sources. Record the introduction version for any change
  described as patch-specific.
- Separate mapping/name changes from removed APIs, signature changes, and
  behavioral changes. Check whether each API and dependency supports the
  exact target.
