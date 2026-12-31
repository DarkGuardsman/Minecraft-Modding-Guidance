# NeoForge target versions

Use this page to choose targets for future NeoForge migration guides. It is a
dated inventory of release lines visible in NeoForge announcements and the
[official changelog](../../references/neoforge-changelog.md), not a promise that
every line remains actively supported. Check the exact build, Minecraft patch,
and mod ecosystem before starting a migration.

## Existing guidance

- [Minecraft 1.20.1 Forge to 1.20.2 NeoForge](1.20.1_to_1.20.2/README.md)
  covers the initial loader transition.
- [Minecraft 1.20.6 to 1.21.1 NeoForge](1.20.6_to_1.21.1/README.md) is the
  latest migration route currently documented here.

## Later target lines

NeoForge's [versioning rules](../../references/neoforge-versioning.md) explain
how loader versions correspond to Minecraft versions. The following lines are
useful target candidates after the repository's 1.21.1 route; the table does
not imply that every build in a line has the same API or stability.

| Minecraft target | NeoForge line | Migration planning note |
| --- | --- | --- |
| 1.21.2 | 21.2 | Immediate sequential target after the existing 1.21.1 route. |
| 1.21.3 | 21.3 | Successive 1.21-series target. |
| 1.21.4 | 21.4 | Successive 1.21-series target. |
| 1.21.5 | 21.5 | Successive 1.21-series target. |
| 1.21.6 | 21.6 | Successive 1.21-series target. |
| 1.21.7 | 21.7 | Successive 1.21-series target. |
| 1.21.8 | 21.8 | Successive 1.21-series target. |
| 1.21.9 | 21.9 | Successive 1.21-series target. |
| 1.21.10 | 21.10 | Successive 1.21-series target. |
| 1.21.11 | 21.11 | Latest 1.21-series target. |
| 26.1 | 26.1 | New year-based Minecraft version line. |
| 26.2 | 26.2 | New year-based Minecraft version line. |
| 26.3 | 26.3 | Non-beta build listed. |
| 26.4 | 26.4 | Latest listed build is beta; target label discrepancy below. |

The [NeoForge 21.11 release announcement](../../references/neoforge-21.11-release.md)
confirms the Minecraft 1.21.11 and NeoForge 21.11 pairing. The 26.4 changelog
entry labels its target `1.26.4`, while the [versioning documentation](../../references/neoforge-versioning.md)
and [26.4 primer](../../references/neoforge-migration-primer-26.4.md) use
`26.4`. This label discrepancy remains unresolved; confirm the target in its
exact MDK.

## Choosing the next guide

- For a strictly sequential guide series, continue from 1.21.1 to 1.21.2
  (`21.2`). Confirm that the exact target build is available before documenting
  it.
- For a non-beta target observed on 2026-12-31, the changelog lists builds for
  26.3 and a latest `26.4.1.7-beta` build. Choose 26.3 when the guide requires
  a non-beta target; treat 26.4 as beta-scoped until the changelog shows
  otherwise. Resolve the 26.4 label discrepancy above against the exact MDK.
- A guide that skips intervening Minecraft or NeoForge lines must review the
  changes across the full version gap. Do not treat this list as a substitute
  for checking release notes, the exact MDK, and mapped target sources.

Recheck the changelog when choosing each new guide target and add a dated note
if the recorded recommendation changes.