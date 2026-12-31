# Forge 1.15 to 1.16 porting primer

## Source

- Name: `1.15-1.16 Minecraft Modding Primer`, by 50ap5ud5.
- URL: <https://gist.github.com/50ap5ud5/f4e70f0e8faeddcfde6b4b1df70f83b8>.
- Version: Gist revision
  `ff86e2b652fd880ece457dd5228ed563bd439357`, the revision read on 2026-12-31.
  The primer describes its scope as 1.15.2 to 1.16.5 and calls itself a
  high-level, non-exhaustive overview.

## How it was referenced

- Read the rendered Gist and checked its revision through the Gist Git remote
  on 2026-12-31. Used as a migration inventory; confirm API details against the
  exact target Forge source and development kit.

## When it was referenced

- 2026-12-31

## What it was used for

- [Minecraft 1.15 to 1.16 migration route](../development/migration/1.15_to_1.16/README.md)
- [Forge migration checklist](../development/migration/1.15_to_1.16/forge/README.md)
- [Preparation and build](../development/migration/1.15_to_1.16/forge/preparation.md)
- [Code and runtime changes](../development/migration/1.15_to_1.16/forge/code-and-runtime.md)
- [API changes with source evidence](../development/migration/1.15_to_1.16/forge/api-changes.md)
- [Content, resources, and saved data](../development/migration/1.15_to_1.16/forge/content-and-resources.md)
- [Migration verification](../development/migration/1.15_to_1.16/forge/verification.md)
- [DataFixerUpper (Minecraft code)](../terms/minecraft-code/data-fixer-upper.md)
- [Codec (Minecraft code)](../terms/minecraft-code/codec.md)
- [Registry key (Minecraft code)](../terms/minecraft-code/registry-key.md)

## Corrections

None known. The primer is non-exhaustive and covers a particular source and
target pair; this migration route treats its API details as items to confirm,
not as a substitute for the target source.
