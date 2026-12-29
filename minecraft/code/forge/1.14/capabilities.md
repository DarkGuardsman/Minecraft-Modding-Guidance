# Capabilities

How Forge exposes features such as item handling on tile entities, entities and
item stacks. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Capabilities (read 2026-12-28). Code samples are not copied because the
page uses older class names; see the correction recorded in the reference
document.

## Concept

A capability is an interface, a default implementation, and a storage handler
for saving and loading. Forge supports capabilities on `TileEntity`, `Entity`,
`ItemStack`, `World` and `Chunk`.

Forge provides three: `IItemHandler`, `IFluidHandler`, `IEnergyStorage`.

## Using one

- Query through `ICapabilityProvider`. The facing argument is optional; `null`
  means the request is from inside the block or the side is not known.
- Get the capability instance from a constant such as
  `CapabilityItemHandler.ITEM_HANDLER_CAPABILITY`, or from a field annotated
  with `@CapabilityInject`. That field stays `null` if the capability was never
  registered.
- Use direct checks. The documentation says capability tests can run many
  times per tick and must be fast.

## Exposing one

- Give each owning object its own instance.
- Override the provider's capability methods, return your instance for the
  matching capability and fall back to `super` otherwise.
- Attach to entities, item stacks, worlds and chunks with
  `AttachCapabilitiesEvent`, which has five valid type parameters, one per
  supported object. The type cannot be narrower than those five; check the
  object's actual type inside the handler.

## Creating one

Register with `CapabilityManager.INSTANCE.register(...)`, passing the interface
class, a `Capability.IStorage` and a factory for the default implementation.
The Loading Stages page says to register capabilities in `FMLCommonSetupEvent`
(see [Events and load stages](events-and-load-stages.md)). A capability for
internal use may return `null` from the factory; then the storage is never
called.

## Persistence and sync

- Chunks and tile entities are saved only when marked dirty. Mark the owner
  dirty when capability state changes. `ItemStackHandler.onContentsChanged` is
  the documented hook.
- Capability data is not sent to clients by default. Write your own packets for
  spawn, change, and new-viewer cases.
- Data does not survive player death by default. Copy it in `PlayerEvent.Clone`;
  its `wasDead` field separates death from returning from the End.

## Unverified

- Exact 1.14 names for the facing enum and NBT base type in the capability
  methods. Needs confirmation against the project's Forge version.
