# Data generation

Forge's 1.14 data generators write mod assets and data from Java providers.
Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
pages Data Generators and Model Providers (read 2026-12-29).

## Run and select output

- The MDK build file configures a `runData` task.
- The generator separates client assets (`assets`) from server data (`data`),
  and also supports development-tool and report modes.
- `GatherDataEvent` fires on the mod event bus when data generation is being
  configured. The event provides the `DataGenerator`; add providers to it.
- The documentation lists providers for language files, models and blockstates,
  loot tables, recipes, and tags.

## Model-provider API discrepancy

The documentation's Model Providers page says `ItemModelProvider` overrides
`generateModels()`. At the matching Forge source commit, `ModelProvider` declares
`registerModels()`, and `BlockStateProvider` exposes
`registerStatesAndModels()`. The checked source is recorded in
[MinecraftForge source 1.14.x](../../../../references/minecraftforge-source-1.14.md).
Use the source signature for the target branch; the disagreement is recorded in
the [Forge documentation reference](../../../../references/forge-documentation-1.14.md).