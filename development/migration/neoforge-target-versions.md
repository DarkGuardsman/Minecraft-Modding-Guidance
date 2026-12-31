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
  route for the preceding 1.21 update.
- [Minecraft 1.21.1 to 26.3 NeoForge](1.21.1_to_26.3/README.md) covers the
  intervening version transitions through the latest non-beta target recorded
  here.

## Later target lines

NeoForge's [versioning rules](../../references/neoforge-versioning.md) explain
how loader versions correspond to Minecraft versions. The following lines are
the targets covered by the route from 1.21.1 through 26.3, plus the beta-scoped
26.4 candidate; this list does not imply that every build in a line has the
same API or stability.

- Minecraft 1.21.2 pairs with NeoForge 21.2; first sequential target.
- Minecraft 1.21.3 pairs with NeoForge 21.3; successive 1.21-series target.
- Minecraft 1.21.4 pairs with NeoForge 21.4; successive 1.21-series target.
- Minecraft 1.21.5 pairs with NeoForge 21.5; successive 1.21-series target.
- Minecraft 1.21.6 pairs with NeoForge 21.6; successive 1.21-series target.
- Minecraft 1.21.7 pairs with NeoForge 21.7; successive 1.21-series target.
- Minecraft 1.21.8 pairs with NeoForge 21.8; successive 1.21-series target.
- Minecraft 1.21.9 pairs with NeoForge 21.9; successive 1.21-series target.
- Minecraft 1.21.10 pairs with NeoForge 21.10; successive 1.21-series target.
- Minecraft 1.21.11 pairs with NeoForge 21.11; final 1.21-series target.
- Minecraft 26.1 pairs with NeoForge 26.1; year-based version line.
- Minecraft 26.2 pairs with NeoForge 26.2; year-based version line.
- Minecraft 26.3 pairs with NeoForge 26.3; non-beta build listed.
- NeoForge 26.4's latest listed build is beta; the Minecraft label is disputed.

The [NeoForge 21.11 release announcement](../../references/neoforge-21.11-release.md)
confirms the Minecraft 1.21.11 and NeoForge 21.11 pairing. The 26.4 changelog
entry labels its target `1.26.4`, while the [versioning documentation](../../references/neoforge-versioning.md)
and [26.4 primer](../../references/neoforge-migration-primer-26.4.md) use
`26.4`. This label discrepancy remains unresolved; confirm the target in its
exact MDK.

## Choosing the next guide

- The [1.21.1-to-26.3 route](1.21.1_to_26.3/README.md) covers the consecutive
  source transitions through 26.3. Its 26.4 continuation remains beta-scoped
  according to the dated changelog check; wait for a non-beta build before
  extending the stable route.
- For a non-beta target observed on 2026-12-31, the changelog lists builds for
  26.3 and a latest `26.4.1.7-beta` build. Choose 26.3 when the guide requires
  a non-beta target; treat 26.4 as beta-scoped until the changelog shows
  otherwise. Resolve the 26.4 label discrepancy above against the exact MDK.
- A guide that skips intervening Minecraft or NeoForge lines must review the
  changes across the full version gap. Do not treat this list as a substitute
  for checking release notes, the exact MDK, and mapped target sources.

Recheck the changelog when choosing each new guide target and add a dated note
if the recorded recommendation changes.
