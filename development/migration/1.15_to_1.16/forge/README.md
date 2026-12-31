# Forge: 1.15.x to 1.16.x

Use this checklist for a Forge port from Minecraft 1.15.x to 1.16.x. The
official Forge index links a high-level primer for 1.15.2 to 1.16.5; it does
not replace checking the exact Minecraft, Forge, mappings, and development kit
used by the project. Its world-generation changes include changes made in
1.16.2, while Forge's documentation identifies Mojang mappings as the default
for 1.16.5 MDKs. See the
[Forge documentation reference](../../../../references/forge-documentation-1.16.md)
and [porting-primer reference](../../../../references/forge-porting-primer-1.15-to-1.16.md).

- [Preparation and build](preparation.md): preserve a baseline, select the
  exact target, and check metadata and mappings.
- [API changes with source evidence](api-changes.md): compare lifecycle work,
  biome and reload events, dimension helpers, and the mod-loading context.
- [Code and runtime](code-and-runtime.md): world generation, dimensions,
  registries, serialization, and rendering.
- [Content, resources, and saved data](content-and-resources.md): data-driven
  resources, metadata, and old-world checks.
- [Verification](verification.md): build, dedicated-server, world-generation,
  rendering, and save-data checks.

The previous [Forge migration route](../../1.14_to_1.15/forge/README.md) can
help locate patterns from the source-version path; it does not guarantee that
those APIs or examples are unchanged in 1.16.
