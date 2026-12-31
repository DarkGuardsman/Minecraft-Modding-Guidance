# Forge: 1.19.2 to 1.20.1

Use this route for a Forge migration from Minecraft 1.19.2 to 1.20.1. The
[official Forge 1.20 porting index](../../../../references/forge-documentation-1.20.md)
links separate primers for the intervening
1.19.3 and 1.19.4 releases and for 1.19.4 to 1.20; read all three when
migrating directly from 1.19.2. The route's API examples compare pinned Forge
builds and are not an exhaustive source diff.

- [Preparation and build](preparation.md): preserve a baseline, select the
  exact target, and follow the intermediate-version primer sequence.
- [API changes with source evidence](api-changes.md): compare selected
  creative-tab, networking, capability, event, and client-helper APIs.
- [Code and runtime](code-and-runtime.md): migrate used APIs and review
  behavior on client and server.
- [Content, resources, and saved data](content-and-resources.md): review 1.20
  pack formats, gameplay data, and old-world behavior.
- [Verification](verification.md): exercise registrations, data reloads,
  multiplayer, and representative saves.

The source comparison uses Forge `1.19.2-43.4.0` and `1.20.1-47.4.0`. It does
not establish that every Forge build in either Minecraft release line has the
same APIs.
