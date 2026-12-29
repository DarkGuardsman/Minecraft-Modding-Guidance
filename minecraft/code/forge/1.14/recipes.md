# Recipes

Forge 1.14 loads recipes from data-pack JSON. Source: [Forge documentation
1.14.x](../../../../references/forge-documentation-1.14.md), page Recipes (read
2026-12-29). For code-defined recipes and registry dependencies, see
[Custom recipes](../recipes.md).

- Recipe files are under `data/<namespace>/recipes/`; the file path determines
  the recipe's resource name.
- Shaped recipes use a pattern and key map. Shapeless recipes use an ingredient
  list. Ingredients can refer to items or tags.
- A recipe's result declares the output item and can declare a count.
- Recipe-book unlocking uses advancements; the documentation says an
  advancement must exist for the recipe to unlock when an ingredient is obtained.

The official page's JSON example contains trailing commas, which are invalid in
JSON. Do not copy those commas. The page also has an unresolved placeholder link
for its Advancement reference; this is recorded in the
[Forge documentation reference](../../../../references/forge-documentation-1.14.md).