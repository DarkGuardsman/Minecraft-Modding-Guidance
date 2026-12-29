# Data packs and resources

Forge mods provide both client resources and gameplay data. Source:
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
pages Resources and Datapacks (read 2026-12-29).

- `assets/<namespace>/` contains client resources such as models, textures, and
  language data.
- `data/<namespace>/` contains gameplay data such as recipes, loot tables,
  advancements, and tags.
- In the MDK layout, both roots are under `src/main/resources`.
- A `ResourceLocation` combines a namespace and a path. Use the mod id as the
  namespace for the mod's own files unless a different namespace is intentional.
- Packs are layered. The documentation says higher-priority packs override
  lower-priority files, while language data and tags merge; the `replace` field
  controls replacement behavior for tags.

See [File locations](file-locations.md), [Recipes](recipes.md),
[Tags](tags.md), and [Localization](localization.md) for topic-specific paths.