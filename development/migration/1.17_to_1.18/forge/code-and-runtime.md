# Code and runtime changes

Use the scoped [API comparison](api-changes.md) and check every used name,
signature, and behavior against the selected Forge target.

## Block entities and menus

- Move custom block-entity writes from `save(CompoundTag)` to
  `saveAdditional(CompoundTag)` as described by the target documentation.
  Preserve the superclass calls, reserved tag names, dirty-state marking, and
  any separate capability serialization.
- Review each menu registration that uses `IForgeContainerType` and migrate it
  to `IForgeMenuType` and the target `IContainerFactory` package. Exercise both
  the server menu constructor and the client constructor that reads extra data
  from `FriendlyByteBuf`.
- Test block-entity load, save, and reload with representative 1.17.1 data.
  Compilation does not establish that custom data survives a target-world save.

## Client rendering and tooltips

- Replace `RenderWorldLastEvent` handlers with a suitable
  `RenderLevelStageEvent` stage. The similarly named
  `RenderLevelLastEvent` exists in the pinned target but is deprecated for
  removal; its stage-specific replacement is not one-to-one. Verify ordering,
  translucent rendering, and compatibility with other overlays in-game.
- Update tooltip handlers to the target `RenderTooltipEvent` signatures,
  including the `PoseStack` accessor and `Pre` constructor. Use
  `GatherComponents` only when the handler needs to change or inspect tooltip
  components at that phase; it existed in both compared versions.
- Keep client-only event handlers and renderer references out of dedicated
  server loading paths. Test client startup and a dedicated server separately.

## Other used APIs

- Review capabilities, event-bus registration, lifecycle work, networking,
  renderers, and overridden Minecraft methods. Forge lifecycle events can run
  in parallel; keep thread-sensitive work scheduled through the target event's
  supported mechanism.
- Review all custom world-generation code and resources separately; see
  [content and saved-data checks](content-and-resources.md). The larger 1.18
  world changes make old coordinate assumptions unsafe even when an API still
  compiles.
- Treat import changes as clues, not proof of an equivalent API. Record
  whether each change is a mapping rename, package move, signature change,
  removal, or behavior change, and test the affected feature.
