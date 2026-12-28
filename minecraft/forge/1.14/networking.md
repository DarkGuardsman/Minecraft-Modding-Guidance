# Networking with SimpleImpl

How to send custom data between the logical client and logical server. Source:
[Forge documentation 1.14.x](../../../references/forge-documentation-1.14.md),
page Networking, SimpleImpl (read 2026-12-28). The other Networking pages
(Overview, Entities) were not read. Why packets are required between sides:
[Sides](sides.md).

## Channel

- SimpleImpl is the packet system built on `SimpleChannel`. The documentation
  calls it by far the easiest way to send custom data.
- Create the channel once, as a static field in a separate class, with
  `NetworkRegistry.newSimpleChannel(name, versionSupplier, clientAccepts, serverAccepts)`.
  The name is a `ResourceLocation`. The two predicates check whether the other
  side's protocol version is compatible.
- If your mod does not require the other side to have the channel, or to be
  Forge at all, handle the "meta-versions" defined in `NetworkRegistry` in those
  predicates. Returning `false` for both means the channel must be present on
  the other end. These values are also used for the compatibility mark in the
  multiplayer server list.

## Registering packets

`registerMessage` takes five parameters:

1. A discriminator: an ID unique per channel. The documentation suggests a local
   counter and `id++`.
2. The packet class.
3. An encoder `BiConsumer<MSG, PacketBuffer>`.
4. A decoder `Function<PacketBuffer, MSG>`.
5. A handler `BiConsumer<MSG, Supplier<NetworkEvent.Context>>`.

Parameters three to five can be method references.

## Handling packets

- Packets are handled on the network thread by default. Do game work inside
  `ctx.get().enqueueWork(Runnable)` so it runs on the main thread.
- Call `ctx.get().setPacketHandled(true)` once handling is done.
- `ctx.get().getSender()` returns the player who sent a packet to the server.
- Be defensive on the server. A client can send unexpected data. The
  documentation names arbitrary chunk generation as the common flaw: the server
  trusts a client-sent block position and loads or generates the chunk. Only
  access blocks and tile entities when the position is loaded; the page names
  `world.isBlockLoaded(pos)` for this.

## Sending

- Client to server: `INSTANCE.sendToServer(message)`.
- Server to client: `INSTANCE.send(PacketDistributor.X.with(...), message)`.
  Documented targets are `PLAYER`, `TRACKING_CHUNK` and `ALL`. More types are in
  the `PacketDistributor` class.

## Capability and tile entity data

Capability data is not synced to clients by default; see
[Capabilities](capabilities.md#persistence-and-sync).

## Unverified

- The page's samples use `EntityPlayerMP` and refer to
  `IThreadListener.addScheduledTask`, which are 1.12 names. Needs confirmation
  of the 1.14 class for the sender (`getSender()` return type) against the
  project's Forge version. Recorded in the reference document.
- Whether `world.isBlockLoaded` is the 1.14 method name. Unverified.
