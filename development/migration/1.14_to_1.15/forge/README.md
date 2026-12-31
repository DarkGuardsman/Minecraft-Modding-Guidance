# Forge: 1.14.x to 1.15.x

Use this checklist for a Forge port from Minecraft 1.14.x to 1.15.x. The
official Forge porting index links a primer by williewillus; that primer says
the rendering changes are the main migration work and gives a high-level
inventory of those changes. It does not replace checking the exact Minecraft,
Forge, mappings, and development kit used by the project. See the
[Forge documentation reference](../../../../references/forge-documentation-1.15.md)
and [porting-primer reference](../../../../references/forge-porting-primer-1.14-to-1.15.md).

- [Preparation and build](preparation.md): preserve a baseline, select the
  target build, and inventory model and rendering paths.
- [API changes with source evidence](api-changes.md): compare verified event,
  model-loader, render-layer, import, and method-signature examples.
- [Code and runtime](code-and-runtime.md): Forge model loaders, render batching,
  and API checks.
- [Content, resources, and saved data](content-and-resources.md): resource and
  identifier checks, generated data, and save compatibility.
- [Verification](verification.md): build, client/server, visual, and save-data
  checks.

The existing [Forge 1.14 guidance](../../../../minecraft/code/forge/1.14/README.md)
is a starting point for concepts that carry forward, not proof that its APIs or
examples are unchanged in 1.15.
