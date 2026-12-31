# API changes with source evidence

This page compares Forge `1.18.2-40.2.21` and `1.19.2-43.4.0`. These pinned
builds are examples, not proof that every Forge build in either Minecraft
release line has identical APIs. See the [Forge 1.18 source reference](../../../../references/minecraftforge-source-1.18.md),
[Forge 1.19 source reference](../../../../references/minecraftforge-source-1.19.md),
the [Forge 1.18 documentation reference](../../../../references/forge-documentation-1.18.md),
and the [Forge 1.19 documentation reference](../../../../references/forge-documentation-1.19.md).

## Biome customization

Forge `1.18.2-40.2.21` contains
`net.minecraftforge.event.world.BiomeLoadingEvent`, whose event exposes
biome generation and mob-spawn builders. The Forge `1.19.2-43.4.0` source
artifact does not contain that event. It provides the codec-backed
`net.minecraftforge.common.world.BiomeModifier` API, ordered modification
phases, and built-in modifiers for adding or removing placed features and mob
spawns. These are not a one-for-one replacement for every mutation made in a
`BiomeLoadingEvent` handler.

For supported feature and spawn changes, migrate the intent to the target's
data-driven biome-modifier format. Check modifier selection, order, and
resource data against the target source. If the old handler changes other
biome properties or requires behavior outside the built-in modifiers, inspect
the target custom-modifier and codec APIs; do not assume the former event
behavior is preserved automatically.

## Registry events

Forge `1.18.2-40.2.21` contains
`net.minecraftforge.event.RegistryEvent.Register<T>`, which exposes the
registry being populated. The 1.19.2 source artifact instead provides
`net.minecraftforge.registries.RegisterEvent`, whose registration methods
identify a registry key and entry name. Update direct event handlers against
the target declaration. The 1.19 documentation recommends `DeferredRegister`
for normal object registration; code already using that pattern may not need
to move to a direct event handler.

## Player-chat event APIs

In Forge `1.18.2-40.2.21`, `ClientChatEvent` has `getMessage()` and
`setMessage(String)`. In `1.19.2-43.4.0`, the public setter is absent; the
event still exposes `getMessage()` and `getOriginalMessage()`. Do not carry
forward code that changes outgoing text through this event without checking
the target's replacement or intended behavior.

`ClientChatReceivedEvent` also changes shape. The 1.18 constructor takes a
`ChatType`, message `Component`, and nullable sender UUID; the 1.19 constructor
takes `ChatType.Bound`, message `Component`, `PlayerChatMessage`, and
`MessageSigner`. Its `getType()` and `getSenderUUID()` accessors are replaced
by `getBoundChatType()`, `getPlayerChatMessage()`, `getMessageSigner()`, and
`isSystem()`. Update listeners according to whether they handle system or
player messages and preserve the signed-message context where required.

`ServerChatEvent` changes from string/component and filtered-message accessors
to `getRawText()` and component-based `getMessage()` / `setMessage(Component)`.
The target event also exposes `canChangeMessage()`; its source documents that
`setMessage` has no effect when changing the message is disallowed. Verify
cancellation, message mutation, filtering, and delivery in multiplayer rather
than treating the similarly named events as signature-only changes.

## Scope of the comparison

These examples cover selected Forge API changes, not every Forge or vanilla
signature change. Compare all used events, helpers, registry lookups, world
generation calls, chat hooks, and Minecraft overrides with the mapped target
source. Keep mapping-only renames separate from removed APIs and behavior
changes, and test the affected feature rather than relying on compilation
alone.
