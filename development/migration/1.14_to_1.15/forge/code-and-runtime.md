# Code and runtime changes

The [porting primer](../../../../references/forge-porting-primer-1.14-to-1.15.md)
centers its 1.15 changes on rendering. Use the target-version documentation and
source to confirm class and method names; the primer is not a complete API
reference.

See the [source-checked API examples](api-changes.md) for specific changes to
`RenderWorldLastEvent`, model loaders, render layers, and block-render
signatures. The examples compare one 1.14.4 and one 1.15.2 source point; verify
the exact project target before applying them.

## Model loading

- Find Forge-specific model logic encoded in blockstate JSON. The primer says
  Forge blockstate JSON model loading was removed and the vanilla model JSON
  format gained a `loader` field for custom loaders. Migrate each use to the
  target's model-loader mechanism and test that the model loads in the target
  client.
- Review model JSON and resource paths affected by custom loading. Do not assume
  a successful Java compile verifies that model resources load.

## Rendering

- Audit direct OpenGL and `GlStateManager` use. The primer recommends using
  batched rendering when `MatrixStack` and `IRenderTypeBuffer` are available,
  instead of issuing immediate OpenGL calls in those paths. See
  [batched rendering](../../../../terms/minecraft-code/batched-rendering.md).
- Update renderer method signatures and transformations against the target
  source. The primer notes that some signatures gained lightmap and overlay
  coordinates, and describes moving matrix transforms to `MatrixStack`.
- Where custom geometry is drawn, choose an appropriate `RenderType` and write
  vertices to its buffer through the target API. The primer describes render
  types as carrying render state and geometry being batched for drawing; do not
  rely on implementation details of the buffer implementation.
- Audit uses of global color state. The primer says vertex color belongs in
  vertex data in the new rendering approach; verify the needed vertex format
  and consumer APIs against the target build.
- Recheck block render-layer setup and custom model-loader registration against
  the target Forge source. The primer names `RenderTypeLookup` and client setup
  as the render-layer mechanism; confirm the available methods in the selected
  version before porting.

## Other code paths

The primer describes non-rendering changes as limited, but does not establish
that every mod API is unchanged. Compile and test registrations, events,
networking, capabilities, world generation, and other systems the mod uses
against the exact 1.15 target. Keep client-only rendering classes out of
dedicated-server loading paths; use the repository's [Forge 1.14 sides
guidance](../../../../minecraft/code/forge/1.14/sides.md) as earlier-version
context and verify it against the target.
