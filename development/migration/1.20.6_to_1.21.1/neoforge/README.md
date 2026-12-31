# NeoForge: 1.20.6 to 1.21.1

Use this route for an existing NeoForge project moving from Minecraft 1.20.6
to 1.21.1. The pinned example target is NeoForge `21.1.235`, but the route does
not establish that every 21.1.x build has identical APIs. Start from the exact
target MDK and verify all changes in its mapped sources.

- [Preparation](preparation.md): preserve a working baseline, pick an exact
  target, and read the intermediate-version primers.
- [API changes](api-changes.md): review selected vanilla and NeoForge changes
  that affect imports, method calls, and data files.
- [Code and runtime](code-and-runtime.md): migrate used APIs and check client,
  server, and integrations.
- [Content and resources](content-and-resources.md): review data paths,
  enchantment data, and saved-world behavior.
- [Verification](verification.md): exercise builds, data reloads, client and
  server behavior, and representative saves.

The [NeoForge 21.0 announcement](../../../../references/neoforge-21.0-release.md)
records loader changes introduced in the 21.0 series. The
[1.20.6-to-1.21 and 1.21-to-1.21.1 primers](../../../../references/neoforge-migration-primers-1.21.md)
cover vanilla changes only; neither replaces inspection of the exact NeoForge
target.
