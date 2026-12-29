# Sides

Client and server code are separate, and mixing them causes bugs that may not
show up in a single-player test. Source:
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Sides (read 2026-12-28).

## The four meanings of client and server

- Physical client: the whole program started from the launcher.
- Physical server: the dedicated server program with no playable GUI.
- Logical server: game logic such as mob spawning, inventories, health and AI.
  It runs inside both physical sides.
- Logical client: accepts player input and shows server information to the
  player.

In code, `Dist` is the physical side and `LogicalSide` is the logical side. A
single-player world is a logical server and a logical client inside a physical
client, so `Dist` is always `CLIENT` there.

## Checks the documentation lists

- `world.isRemote`: `true` means the world runs on the logical client. Use it
  before running game logic, for example damaging a player or processing items
  in a machine. The documentation calls it the default check.
- `DistExecutor`: runs code only on one physical side. Use it when a method
  references classes that exist on one physical side only, such as anything in
  `net.minecraft.client`.
- `Thread.currentThread().getThreadGroup() == SidedThreadGroups.SERVER`: likely
  logical server when no `World` is available. The documentation words this as
  "likely", so treat it as a heuristic.
- `FMLEnvironment.dist` and `@OnlyIn(Dist)`: physical side known at startup;
  `@OnlyIn` strips members from the other physical side.

## Common mistakes named by the documentation

- Passing data from logical server to logical client through static fields in
  single player. Always use network packets between logical sides.
- Referencing physical-client-only classes such as `Minecraft` from common code
  that can run on the logical server. This works when debugging in a physical
  client and crashes on a dedicated server.

## One-sided mods

- Forge removed the sidedness attribute from `mods.toml`, so mods are expected
  to load on both sides. For a client-only mod, register event handlers inside
  a `DistExecutor` call.
- A one-sided mod should override the `DISPLAYTEST` extension point so the
  game does not treat the mod as required on the other side. The documentation
  gives a `ModLoadingContext` registration with `FMLNetworkConstants.IGNORESERVERONLY`
  for this. Copy it from the source page for your exact Forge build.

## Testing consequence

An in-process test cannot show that code is safe on a dedicated server. Run
`runServer` as described in [Project structure](project-structure.md) for mods
that target servers. See [Testing](testing.md) for what the in-process tests
cover.
