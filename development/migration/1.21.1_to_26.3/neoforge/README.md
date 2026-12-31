# NeoForge: 1.21.1 to 26.3

Use this staged route for an existing NeoForge project. The checkpoints cover
Minecraft 1.21.1 → 1.21.2 → (optional 1.21.3) → 1.21.4 → 1.21.5 → 1.21.6 →
1.21.7 → 1.21.8 → 1.21.9 → 1.21.10 → 1.21.11 → 26.1 → 26.2 → 26.3. The
1.21.4 vanilla primer explicitly covers projects starting from either 1.21.2 or
1.21.3; it does not document a separate 1.21.2-to-1.21.3 migration.

26.3 is the latest non-beta line recorded in the dated
[NeoForge target inventory](../../neoforge-target-versions.md). The 26.4 line
was beta-marked in that check and is intentionally outside this route. Confirm
the exact Minecraft, NeoForge, build-plugin, and Java versions in the target
MDK before applying any item below.

- [Preparation](preparation.md): preserve a baseline and plan staged or direct
  migration work.
- [API changes](api-changes.md): selected vanilla and NeoForge checkpoints by
  source and target version.
- [Code and runtime](code-and-runtime.md): update used APIs, tooling, and
  integrations against each target.
- [Content and resources](content-and-resources.md): review recipes, model
  data, tags, generated output, and saves.
- [Verification](verification.md): build and exercise each chosen stage, then
  record the exact tested range.
