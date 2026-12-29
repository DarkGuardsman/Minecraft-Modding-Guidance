# Tags

Tags are data-pack-defined sets of blocks, items, fluids, or other supported
values. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Tags (read 2026-12-29).

- Tag JSON files live under `data/<namespace>/tags/`; the path identifies the
  tag. A mod can define its own tag or add entries to another namespace's tag.
- The documentation describes Forge's optional and remove entry lists in
  addition to vanilla values and `replace` behavior.
- Block, item, and fluid tags are synchronized from server to clients on login
  and reload; function tags are not synchronized.
- Tag collections can be replaced during a resource reload. Do not retain a
  collection or tag object across reloads unless using the documented wrapper or
  refreshing it from a reload listener.
- Use shared vanilla or Forge tags when they match the content; this allows
  recipes and other mods to refer to groups instead of one specific item.

Tags also work as recipe ingredients; see [Recipes](recipes.md).