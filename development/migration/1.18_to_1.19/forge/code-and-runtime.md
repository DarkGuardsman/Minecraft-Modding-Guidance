# Code and runtime changes

Use the scoped [API comparison](api-changes.md) and check every used name,
signature, and behavior against the selected Forge target.

## World generation and biome modifiers

- Find every `BiomeLoadingEvent` handler and record what it changes: placed
  features, mob spawns, climate, effects, category, or other data. The target
  removes this event; the built-in biome modifiers cover selected feature and
  spawn operations, not every event mutation.
- Move supported feature and spawn additions or removals to the target's
  data-driven biome-modifier system. Validate the selected biome holders,
  placed features, spawn entries, and modification order against the target
  source and generated data.
- If a handler performs an unsupported kind of edit, investigate a custom
  `BiomeModifier` and its codec/serializer requirements. Do not retain a
  deleted event import or silently omit that behavior.
- Test after a full resource/data reload and in a newly created world. Existing
  chunks are not a valid test of changed generation.

## Registries and remaining APIs

- Replace direct `RegistryEvent.Register` usage with the target
  `RegisterEvent` API where needed. Prefer the target-documented
  `DeferredRegister` pattern for ordinary registered objects; preserve
  registration timing and dependencies between entries.
- Review custom registries, registry key lookups, data generation, recipes,
  tags, loot modifiers, and structure/world-generation code against the exact
  target. Compile errors reveal some changes, but not changed behavior or
  resource loading failures.
- Audit client and server event handlers, lifecycle work, networking, and
  integrations separately. Keep client-only references out of dedicated
  server loading paths and verify the mod on both physical sides.

## Chat and multiplayer behavior

If the mod handles chat, follow the source-checked
[event API comparison](api-changes.md#player-chat-event-apis). Update
`ClientChatEvent` listeners that call the removed `setMessage(String)`;
rework `ClientChatReceivedEvent` listeners for the target bound chat type and
signed-message context; and check `ServerChatEvent.canChangeMessage()` before
attempting to change a message.

Minecraft 1.19 introduced secure chat signing. Test message display, mutation,
filtering, and delivery in multiplayer, including how the mod handles signed
player messages and system messages. The
[Minecraft 1.19 release notes](../../../../references/minecraft-java-1.19-release-notes.md)
describe the game-level chat change; compiling an event handler does not prove
that message semantics are preserved.
