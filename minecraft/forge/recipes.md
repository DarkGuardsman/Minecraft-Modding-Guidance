# Custom recipes

A custom recipe is one implemented in code, usually because it matches or
produces stacks that a data-driven recipe cannot describe. It often needs items
or blocks from the mod's registries. If the recipe class reads those registry
entries directly, it cannot be created, matched, or tested without the whole
registry set up, and the recipe and the registration class become tightly
coupled.

## Keep recipes decoupled from registry entries

- Give the recipe class its item and block dependencies as `Supplier` fields,
  not direct reads of the registration class.
- Keep a normal constructor that Forge's recipe serializer calls. It passes the
  real lazy lookups, for example a method reference to the registry holder's
  `get`.
- Add a package-private constructor that accepts the suppliers. Tests call it
  with lightweight fixture items, so no registry has to be initialized.
- Use the suppliers for matching the inputs and for building the result. Do not
  let a helper in the recipe class reach back into the registration class.
- Resolve the suppliers when the recipe is used, not when it is constructed, so
  the recipe can be created before registration has finished.

## Testing a custom recipe

Register the recipe with the test world's recipe manager, then check it through
the normal crafting path, as described in [Testing](1.14/testing.md). Pass
fixture items to the package-private constructor instead of replacing static
registry fields through reflection.

The general pattern is described in
[Java](../../development/java/README.md#decouple-from-hard-dependencies). For
keeping registry lookups lazy, see [Registries](1.14/registries.md).
