# Forge 1.19.4 to 1.20 porting primer

## Source

- Name: `Minecraft 1.19.4 -> 1.20 Mod Migration Primer`, by ChampionAsh5357.
- URL: <https://gist.github.com/ChampionAsh5357/cf818acc53ffea6f4387fe28c2977d56>.
- Version: Gist revision `b278783736643c64e283ee0d9bb9b18a6290f0da`, the
  revision read on 2026-12-31. The primer describes itself as a high-level,
  non-exhaustive overview.

## How it was referenced

- Read the rendered Gist and checked its revision through the Gist Git remote
  on 2026-12-31. Used for the final intermediate migration step; verify API
  details against the exact target Forge source and development kit.

## When it was referenced

- 2026-12-31

## What it was used for

- [Minecraft 1.19 to 1.20 migration route](../development/migration/1.19_to_1.20/README.md)
- [Preparation and build](../development/migration/1.19_to_1.20/forge/preparation.md)
- [API changes with source evidence](../development/migration/1.19_to_1.20/forge/api-changes.md)
- [Code and runtime changes](../development/migration/1.19_to_1.20/forge/code-and-runtime.md)
- [Content, resources, and saved data](../development/migration/1.19_to_1.20/forge/content-and-resources.md)

## Corrections

- 2026-12-31: The primer's capability-holder removal claim matches the pinned
  Forge `1.20.1-47.4.0` artifact: `CapabilityEnergy`,
  `CapabilityFluidHandler`, and `CapabilityItemHandler` are absent there;
  they exist as deprecated classes in the compared `1.19.2-43.4.0` artifact.
  The primer's `SaplingGrowTreeEvent` to `BlockGrowFeatureEvent` mapping does
  not match the pinned target artifact: `ForgeEventFactory.blockGrowFeature`
  still posts `SaplingGrowTreeEvent`, and target tree/fungus patches call that
  helper; `BlockGrowFeatureEvent` is absent. Keep the event discrepancy
  unresolved and check the exact target artifact. See the
  [Forge 1.20.1 source reference](minecraftforge-source-1.20.md).
