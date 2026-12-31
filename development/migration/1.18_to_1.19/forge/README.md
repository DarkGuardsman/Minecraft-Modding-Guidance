# Forge: 1.18.2 to 1.19.2

Use this route for a Forge migration from Minecraft 1.18.2 to 1.19.2. Forge's
1.19 porting index does not list a 1.18-to-1.19 primer, so this guide uses
version-pinned documentation and source comparisons instead of treating a
tutorial as complete guidance. Confirm each change against the selected MDK
and target runtime.

- [Preparation and build](preparation.md): preserve the baseline and update
  the target workspace.
- [API changes with source evidence](api-changes.md): compare biome
  customization, registry events, and chat hooks.
- [Code and runtime](code-and-runtime.md): migrate used APIs and review
  gameplay, client, and server behavior.
- [Content, resources, and saved data](content-and-resources.md): review
  data-pack formats, biome modifiers, world generation, and old saves.
- [Verification](verification.md): exercise representative worlds, fresh
  generation, data reloads, and mod features.

The API examples compare Forge `1.18.2-40.2.21` with
`1.19.2-43.4.0`. They do not prove that other Forge builds in those Minecraft
release lines have identical APIs.
