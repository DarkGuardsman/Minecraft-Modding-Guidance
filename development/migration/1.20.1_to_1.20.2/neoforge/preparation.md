# Preparation

This is both a Minecraft-version update and a loader migration. NeoForged's
user guide recommends Forge on Minecraft 1.20.1 and NeoForge on 1.20.2 and
newer; see the [NeoForge documentation reference](../../../../references/neoforge-documentation-1.20.4.md).

## Record a Forge baseline

- Keep the working Forge branch and its build configuration intact. Create a
  separate porting branch or worktree for NeoForge.
- Record the exact Minecraft and Forge builds, mappings, Gradle wrapper,
  Java toolchain, dependencies, and run configurations from the project.
- Build and exercise the Forge project on a client and dedicated server.
  Save logs and representative world/configuration fixtures for comparison.
- Inventory Forge imports, event subscribers, registry access, capabilities,
  networking, access transformers, mixins, data generation, and integrations.
  Also inventory resource/data identifiers containing `forge` separately
  from Java package names.

## Select and inspect the target

- Select an exact NeoForge 1.20.2 build, then use an MDK for that Minecraft
  version and build plugin. Do not carry the Forge Gradle build forward by
  changing only its version strings.
- The [pinned 1.20.2 NeoForge MDK](../../../../references/neoforge-mdk-1.20.2.md)
  is an example, not a forever-current dependency recommendation. Its recorded
  `20.2.93` build is the basis for this route's setup example.
- Compare the source mod against the target's mapped Minecraft and NeoForge
  sources. Separate mapping/name changes from removed APIs, signature changes,
  and behavior changes.
- Review vanilla 1.20.2 changes separately from NeoForge changes. The
  [Minecraft 1.20.2 release notes](../../../../references/minecraft-java-1.20.2-release-notes.md)
  include gameplay, networking, data-pack, and resource-pack changes.
