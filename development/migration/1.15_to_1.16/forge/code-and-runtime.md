# Code and runtime changes

The [porting primer](../../../../references/forge-porting-primer-1.15-to-1.16.md)
is a high-level migration inventory, not a complete API reference. Confirm
names, signatures, and behavior against the exact Forge target.

The [source-checked API comparison](api-changes.md) records specific Forge
changes between pinned 1.15.2 and 1.16.5 source branches. It does not replace
checking the selected target build or mapped Minecraft source.

## World generation and biomes

- Inventory all biome, structure, feature, and dimension-generation code. The
  primer describes major changes from 1.16.2, where much of world generation
  became data-driven through data packs. Confirm which systems apply to the
  chosen 1.16 target and move or adapt definitions only as required by that
  target.
- Check uses of Forge biome hooks. The primer reports that the edge, ocean, and
  hills biome hooks from 1.15.2 were removed, and notes other missing biome
  extension points. Compare the hooks used by the mod with the selected Forge
  source; do not assume an equivalent hook exists.
- If adding features to existing biomes, verify the target's supported
  extension mechanism and lifecycle. Test actual biome placement and generated
  content in newly created worlds.

## Dimensions and registry access

- Audit dimension registration, lookup, and dimension-type code. The primer
  describes the removal of `DimensionManager`, data-defined dimensions, and
  `RegistryKey`-based dimension references. Check the target Forge API and
  resource format before replacing code; runtime-created dimensions may need a
  different path from static definitions.
- Review code that changes a dimension's lightmap. The primer says the Forge
  lightmap modification hook available in 1.15 and below is not available in
  1.16. Identify any user-visible behavior that relied on it and document a
  verified alternative or limitation.
- Audit registry lookups and comparisons involving biomes, dimensions, and
  other dynamic entries. The primer warns against accessing dynamic registries
  that are unavailable on the client; check side and lifecycle access against
  the target.

## Serialization and rendering

- Review custom JSON and data-generation code for uses of `Codec` and related
  1.16 serialization APIs. The primer describes codecs in data-driven objects
  and notes that parsing can produce partial results; test both valid and
  invalid data and inspect logs for failures.
- Update affected renderer signatures for the target's `MatrixStack` parameter.
  The primer says most rendering methods include it, but GUI methods are an
  exception and some retain older render calls. Check each call site instead of
  applying a global replacement.

## Other used APIs

Compile and test every subsystem the mod uses, including registration, events,
networking, capabilities, recipes, and client/server loading. The primer is not
an exhaustive list of Forge API changes. Keep client-only code out of
dedicated-server loading paths and verify behavior against the selected target.
Compare each event type, helper, import, and overridden method with the
[API-change examples](api-changes.md); do not infer a universal replacement from
one source pair.
