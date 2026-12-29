# Events and load stages

Which bus an event handler belongs on, and when mod initialization runs.
Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
pages Events and Loading Stages (read 2026-12-28).

## Two event buses

- `MinecraftForge.EVENT_BUS`: the main bus for most events.
- The mod event bus, `FMLJavaModLoadingContext.get().getModEventBus()`: for
  initialization events and registration. The documentation's rule of thumb:
  events are on the mod bus when they should be handled during mod
  initialization.

## Writing handlers

- A handler is a `public void` method with `@SubscribeEvent`, in a class you
  register with `bus.register(instance)`.
- A static handler method needs the `Class` passed to `register`.
- `@Mod.EventBusSubscriber` registers static handlers automatically when the
  `@Mod` class is constructed. It accepts a bus, and a `Dist` so client-only
  subscribers do not load on a dedicated server.
- Check `Event#isCancelable()` before `setCanceled`. Cancelling a
  non-cancelable event throws an unchecked `UnsupportedOperationException`.
- `Event.Result` values: `DENY`, `DEFAULT`, `ALLOW`. Each event uses them
  differently, so read the event's Javadoc.
- `@SubscribeEvent` has a `priority` from `EventPriority`: `HIGHEST`, `HIGH`,
  `NORMAL`, `LOW`, `LOWEST`.
- A listener on a parent event class also receives its sub-events.

## Load stages

All are on the mod event bus and run for all mods in parallel. Mods must be
thread safe, especially when calling into other mods. Use `DeferredWorkQueue`
to run code on the main thread.

In order, with the use the documentation names for each:

1. Registration, `RegistryEvent.Register`: register objects. Fires before
   common setup.
2. Setup, `FMLCommonSetupEvent`: read config files, register capabilities.
3. Sided setup, `FMLClientSetupEvent` and `FMLDedicatedServerSetupEvent`:
   physical-side initialization such as key bindings.
4. IMC enqueue, `InterModEnqueueEvent`: send messages to other mods with
   `InterModComms.sendTo()`.
5. IMC process, `InterModProcessEvent`: read messages with
   `InterModComms.getMessages()`.

Other events:

- `FMLServerStartingEvent`: register commands (Loading Stages page).
- Miscellaneous mod-bus events such as `ColorHandlerEvent` and
  `ModelBakeEvent` are not parallel (Events page).

## Conflict in the documentation

The Loading Stages page registers a listener with `FMLModLoadingContext`, while
the Events page uses `FMLJavaModLoadingContext`. In the Forge source, branch
`1.14.x`, only `FMLJavaModLoadingContext` is defined, and the example mod uses
it. Use `FMLJavaModLoadingContext`. Source:
[MinecraftForge source 1.14.x](../../../../references/minecraftforge-source-1.14.md).
This was checked in the source at one commit, not by building a mod.
