# Forge 1.20.1 to NeoForge 1.20.2

NeoForged recommends Forge for Minecraft 1.20.1 and NeoForge for 1.20.2 and
newer. This route is specifically a Forge-to-NeoForge port as well as a
Minecraft-version update; it is not a guarantee that a Forge mod or its
compiled JAR works unchanged on NeoForge.

- [Preparation](preparation.md): preserve a Forge baseline and choose an exact
  NeoForge target.
- [Build and metadata](build-and-metadata.md): start from the matching
  NeoForge MDK and migrate build configuration and loader metadata.
- [API changes](api-changes.md): handle package, event-bus, and registry
  changes with release-specific scope.
- [Code and runtime](code-and-runtime.md): migrate project code, integrations,
  and client/server behavior.
- [Content and resources](content-and-resources.md): review identifiers,
  data/resource packs, and saved-world behavior.
- [Verification](verification.md): exercise the new build on client, server,
  and representative old-world copies.

The setup example uses the NeoForge 1.20.2 MDK snapshot pinned in the
[MDK reference](../../../../references/neoforge-mdk-1.20.2.md). The EventBus
notes follow the 20.2 migration article; registry notes are specific to the
rework introduced in NeoForge `20.2.59-beta`. Check the exact target sources
before applying either set of details.
