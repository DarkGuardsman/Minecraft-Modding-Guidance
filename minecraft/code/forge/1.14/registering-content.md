# Registering content

How blocks, items and other objects are made known to the game. Source:
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Registries (read 2026-12-28). For lazy lookups and testing, see
[Registries](registries.md).

## Two ways to register

1. `DeferredRegister`: keeps a list of suppliers and registers the objects
   during the matching `RegistryEvent.Register`. The documentation calls it
   the newer and documented way. It allows static initializers without their
   usual problems. Create it with the `ForgeRegistries` entry and your mod id,
   call `register(name, supplier)` for each entry, and register the
   `DeferredRegister` on the mod event bus in the mod constructor.
2. `RegistryEvent.Register<T>` on the mod event bus: more flexible. Get the
   registry with `getRegistry()` and call `register` or `registerAll`. The
   documentation says these events fire after the mod constructors and before
   configs load.

## Types that need a factory

Some classes are not registered directly. `TileEntity` has `TileEntityType` and
`Entity` has `EntityType`. Build these with their `*Type.Builder`. A tile
entity type's builder receives the tile entity constructor and the valid
blocks.

## Referencing registered objects

- Do not keep a registered object in a field when you create it. Create and
  register it when its `RegistryEvent.Register` fires. The documentation gives
  support for future dynamic mod loading as the reason.
- Reference registered objects through `RegistryObject` or an `@ObjectHolder`
  field.
- `RegistryObject` values update after the matching registry event fires.
  `DeferredRegister.register` returns one. Create others with
  `RegistryObject.of(ResourceLocation, IForgeRegistry)`. Store it in a
  `public static final` field and call `get()` at the point of use.
- `@ObjectHolder` injects values into `public static` fields after the
  registry event. If the object is missing, a debug message is logged and
  nothing is injected. The documentation lists rules for namespace and name
  inheritance from the class, from `@Mod` and from the field name; read them on
  the source page before relying on a field name as the registry name.

## Custom registries

- Create with `RegistryBuilder` during `RegistryEvent.NewRegistry`.
- The value class must implement `IForgeRegistryEntry`. The documentation
  recommends extending `ForgeRegistryEntry`.
- Retrieve any registry with `GameRegistry.findRegistry(Class)`. Forge's own
  registries are on `ForgeRegistries`.

## Unverified

- Whether `DeferredRegister` has the same constructor and registration call in
  every 1.14 Forge build. The page shows `new DeferredRegister<>(...)`; check
  the project's Forge version. Needs confirmation against the Forge source at
  the project's version.
