# Forge: 1.17.1 to 1.18.2

Use this route for a Forge migration from Minecraft 1.17.1 to 1.18.2. Forge's
1.18 porting index does not list a 1.17-to-1.18 primer, so this guide uses
version-pinned documentation and source comparisons instead of treating a
high-level tutorial as complete guidance. Confirm every change against the
selected MDK and target runtime.

- [Preparation and build](preparation.md): preserve the baseline and update
  the target toolchain.
- [API changes with source evidence](api-changes.md): compare block-entity
  serialization, menu factories, client rendering events, and tooltip events.
- [Code and runtime](code-and-runtime.md): migrate used APIs and test their
  behavior on client and server.
- [Content, resources, and saved data](content-and-resources.md): review
  data-driven content, the 1.18 world-generation changes, and old saves.
- [Verification](verification.md): exercise representative old worlds, fresh
  generation, and mod features.

The API examples compare Forge `1.17.1-37.1.1` with
`1.18.2-40.2.21`. They do not prove that other Forge builds in those Minecraft
release lines have identical APIs.
