# Registries

Registry objects such as blocks and items are resolved when Forge finishes
registration, not when a class loads. Code that reaches into them too early, or
that tests cannot construct without a running game, becomes hard to test.

## Keep lookups lazy and substitutable

- Do not resolve a `RegistryObject` (or similar registry holder) in a static
  initializer or constructor. Call `get()` at the point of use.
- When a class such as a recipe needs registry items, accept them through a
  constructor `Supplier` and keep a normal constructor that supplies the real
  lookups, for example `ItemReg.EXAMPLE::get`. Forge or the mod's own code calls
  the normal constructor; a package-private constructor lets a test pass
  lightweight fixture items.
- Use the supplier consistently for both matching and result creation. Do not
  have a helper in the same class reach back into the registry class directly.
- Apply this narrowly where real registry state is hard to set up. See
  [Java](../../../../development/java/README.md#decouple-from-hard-dependencies)
  for the general pattern and [Custom recipes](../recipes.md) for the recipe
  case.

## Do not replace registry fields in tests

Replacing static registry fields through reflection makes tests depend on global
mutable state and can cause order-dependent failures. Use the supplier seam
above instead. If you must verify the real registrations, write a separate
integration test that bootstraps them.
