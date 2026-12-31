# Forge: 1.12.2 to 1.14.x

Use this checklist for a direct Forge port from Minecraft 1.12.2 to 1.14.x.
Forge's 1.14 porting page says major Forge rewrites happened during 1.13, that
mods generally moved directly to 1.14, and that its own migration coverage is
still incomplete. The linked primer groups 1.13 and 1.14 together, so check each
API against the exact target build and mappings rather than treating the primer
as a complete 1.14 specification. See the
[Forge documentation reference](../../../../references/forge-documentation-1.14.md)
and [porting-primer reference](../../../../references/forge-porting-primer-1.12-to-1.14.md).

- [Preparation and build](preparation.md): baseline, target selection, build
  setup, metadata, and name mapping.
- [Code and runtime](code-and-runtime.md): registration, lifecycle, sides,
  networking, rendering, and open API investigations.
- [Content and resources](content-and-resources.md): metadata variants, tags,
  data-pack resources, and old-world compatibility.
- [Verification](verification.md): build, runtime, content, multiplayer, and
  save-data checks.

The destination pages linked by these checklists describe Forge 1.14 behavior;
they do not guarantee that a 1.12.2 mod's old behavior or saved data will carry
over unchanged.
