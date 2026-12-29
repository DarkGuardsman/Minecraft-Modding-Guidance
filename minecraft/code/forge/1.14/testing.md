# Testing on Forge 1.14

Forge-specific notes that build on the general
[Testing](../../../../development/testing/README.md) and
[JUnit 5](../../../../development/junit5/README.md) guidance.

## Prefer a lightweight in-process Minecraft

When a test needs Minecraft registries, recipes, or menus, prefer a lightweight
in-process test library (for example MinecraftJUnit, published as
`testkit-forge`) over starting the game. It provides a fake world and player and
helpers for crafting, furnaces, and recipe loading. Its feature documentation is
the source for how to use each helper; see the
[testkit Forge documentation](../../../../references/testkit-forge-docs.md)
reference for what was read and at which commit. Do not repeat that
documentation in this repository.

- Create and tear down the test manager in a shared helper with a narrow
  purpose, so each test class only states what it expects.
- Fake worlds do not load data-pack recipes automatically. Load the recipe JSON
  you want to test into the fake world's recipe manager first.
- Loading a single recipe may replace the recipe manager's contents. When
  several recipes must be available together, register them as a batch.
- Use the library's crafting and furnace helpers to assert the input and output
  of a recipe instead of calling a recipe's matching methods directly.

## Placeholder items

Tests that load recipe JSON referring to a mod's items do not start the mod's
registries. Register plain placeholder items for those ids and say so in the
test. Such tests prove that recipes load, match, and produce the declared
output; they do not prove that the mod's real registry entries are wired
correctly.

## Smoke tests versus expectation tests

A test that builds its inputs from the loaded recipe and expects that same
recipe's output proves only that the recipe loads and can be used. It does not
prove the recipe is correct. Add hand-written expectations with the intended
input and output, and for tag-driven ingredients include a few different
matching items.

## Menus

- Keep menu tests focused on a single menu. See [Containers](containers.md).
- For layout tests, assert slot coordinates and counts against explicit expected
  values rather than values derived from the menu itself.
