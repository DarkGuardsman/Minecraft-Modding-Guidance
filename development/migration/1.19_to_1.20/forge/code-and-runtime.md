# Code and runtime changes

Use the scoped [API comparison](api-changes.md), the
[1.19.2-to-1.19.3 primer](../../../../references/forge-porting-primer-1.19.2-to-1.19.3.md),
the [1.19.3-to-1.19.4 primer](../../../../references/forge-porting-primer-1.19.3-to-1.19.4.md),
and the [1.19.4-to-1.20 primer](../../../../references/forge-porting-primer-1.19.4-to-1.20.md)
to review used names, signatures, and behavior against the selected Forge
target.

## Registration and client behavior

- If migrating from 1.19.2, apply the 1.19.3 creative-tab transition: move
  item placement and tab contents to the target tab APIs rather than relying
  on the older item-property association. In Forge 1.20.1,
  `BuildCreativeModeTabContentsEvent` runs only on the logical client; keep
  dedicated-server code from loading client-only classes.
- Review custom tab construction, tab ordering, feature-flag visibility, and
  item population against the target documentation and source. Test the
  resulting tabs in a client rather than treating registration success as
  proof that contents are correct.
- Check registry and event handlers introduced or changed in 1.19.3 and
  1.19.4 against the appropriate primer and exact target. The end-to-end
  version jump includes those intermediate changes.

## Networking and capabilities

- Replace `SimpleChannel.MessageBuilder#consumer` with the target's explicit
  `consumerMainThread` or `consumerNetworkThread` method. Keep world and other
  game-state access on the appropriate main thread, and avoid scheduling the
  same handler twice.
- Replace imports of the legacy capability-holder classes with the matching
  `ForgeCapabilities` constants. The pinned 1.20.1 source no longer contains
  `CapabilityEnergy`, `CapabilityFluidHandler`, or `CapabilityItemHandler`;
  verify other target builds against their source.
- Test packet registration, encode/decode, client-to-server and
  server-to-client flows, and dedicated-server startup. Compilation does not
  establish that packet work runs on a safe thread or that state is synced.

## Events, items, and rendering

- Do not blindly rename `SaplingGrowTreeEvent` to `BlockGrowFeatureEvent`:
  the pinned Forge 1.20.1 source still declares and dispatches the former and
  contains no latter. Follow the [recorded discrepancy](api-changes.md#sapling-growth-event-primer-source-discrepancy)
  and inspect the exact target event dispatch before changing behavior.
- For item-use callbacks, compare the old `IForgeItem#onUsingTick` override
  with the mapped target `Item#onUseTick` signature and check when it runs.
- Replace deprecated `ScreenUtils` drawing calls with target
  `GuiGraphics` methods where applicable. Review model root transforms and
  quad transformation helpers against the target API; the porting primers
  cover helpers that changed across the intermediate releases.
- Apply the 1.19.3 and 1.19.4 changes to damage sources, spawn events, and
  client GUI/rendering where the mod uses them. Do not assume a method with a
  similar name has the same cancellation, threading, or lifecycle behavior.
