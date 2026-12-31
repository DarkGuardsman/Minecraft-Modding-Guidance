# Forge: 1.16.5 to 1.17.1

Use this route for a Forge migration from Minecraft 1.16.5 to 1.17.1. The
[porting primer](../../../../references/forge-porting-primer-1.16-to-1.17.md)
is a high-level, non-exhaustive inventory; it does not replace checking the
selected Forge MDK, mappings, source, and runtime behavior. Forge 1.17 requires
Java 16, and the migration changes the Minecraft names used in source. See the
[Forge documentation reference](../../../../references/forge-documentation-1.17.md)
and [versioned Forge source references](../../../../references/README.md).

- [Preparation and build](preparation.md): preserve the baseline, select the
  exact target, and prepare the Java and mapping transition.
- [API changes with source evidence](api-changes.md): compare capabilities,
  tool actions and tiers, block hooks, mappings, and HUD overlays.
- [Code and runtime](code-and-runtime.md): block entities, capabilities,
  tools, rendering, events, and other used APIs.
- [Content, resources, and saved data](content-and-resources.md): data tags,
  generated resources, metadata, and old-world checks.
- [Verification](verification.md): build, client/server, feature, and
  persistence checks.

The previous [Forge migration route](../../1.15_to_1.16/forge/README.md) can
help locate source-version patterns; it does not guarantee their names or
behavior are unchanged in 1.17.
