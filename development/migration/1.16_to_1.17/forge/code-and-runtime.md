# Code and runtime changes

Use the [porting primer](../../../../references/forge-porting-primer-1.16-to-1.17.md)
to identify likely work, then confirm all names, signatures, and behavior
against the exact Forge target. The source-checked [API comparison](api-changes.md)
records examples from Forge `1.16.5-36.2.39` and `1.17.1-37.1.1`.

## Block entities and saved state

- Update `TileEntity` and `TileEntityProvider` code to the target names
  `BlockEntity` and `EntityBlock`. Check block registration, `newBlockEntity`,
  ticker selection, rendering, events, and client synchronization against the
  selected mapped source and Forge documentation.
- Review block-entity `load` and `save` implementations, reserved tag names,
  capability serialization, and dirty-state marking. Test load, save, and
  reload with representative 1.16.5 data; do not infer compatibility from
  successful compilation.

## Capabilities

- Replace old registration calls that provide `Capability.IStorage` and a
  factory with the 1.17 capability-registration event path as required by the
  target. Use the source-checked [capability comparison](api-changes.md) and
  target Forge documentation.
- Migrate capability lookup to `CapabilityToken` where appropriate. Check
  `Capability.isRegistered()` when registration state matters; a non-null
  capability reference does not by itself prove it has been registered.
- Inspect attached providers, invalidation of `LazyOptional` values,
  serialization, and client synchronization. Test persistent capabilities
  independently of their API registration.

## Tool behavior and block hooks

- Audit harvest-tool and harvest-level declarations, custom tiers, and
  `ToolType` uses. Port mining requirements to target block tags and tier
  ordering; implement action checks only for the behaviors the tool needs.
  Verify mining speed, drops, required-tool behavior, and custom tier order.
- Compare block overrides and event handlers with the mapped 1.17 source.
  The API comparison includes a source-checked `getSlipperiness` to
  `getFriction` example; do not apply this or other name changes globally.
- If code overrides or calls Forge's old position-aware `isAir` hook, verify
  the intended semantics against the target block-state API.

## Rendering, events, and other used APIs

- Port custom HUD drawing to the target overlay registry if used. Verify the
  intended placement relative to vanilla and other mod overlays, and test
  client-only loading on a dedicated server.
- Audit custom shader and direct OpenGL code for the 1.17 rendering changes
  described in the primer. Use target Forge hooks, including shader
  registration, only after checking the exact target API.
- Compare every used event, helper, networking path, renderer, and overridden
  method with the target. Treat `OnDatapackSyncEvent` carefully: the primer
  says it is also available in Forge 1.16.5.
- If the mod uses fluids, world generation, or integrations, inspect each
  target API and resource format rather than assuming it is unchanged or
  relying on the primer's high-level summaries alone.
