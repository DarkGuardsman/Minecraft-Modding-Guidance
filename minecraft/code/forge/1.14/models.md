# Models

Forge 1.14 represents block and item appearance with model resources that can
be replaced by resource packs. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
pages Models, Model Files, and Item Property Overrides (read 2026-12-29).

- A model `ResourceLocation` has a namespace and a context-dependent path. A
  blockstate JSON refers to block models; the documentation gives model paths
  relative to `models/block` in that context.
- Vanilla JSON models describe cuboid elements and their face textures. The
  documentation also describes Forge loaders for OBJ and B3D model files.
- Item model overrides select another model when item-property values meet a
  threshold. The documentation describes property values as floats and notes
  that an override applies at or above its specified value.
- Keep custom property registration and model loading on the client where they
  reference client-only model classes; verify the exact method names against
  the target Forge source before using examples.

Use [Data generation](data-generation.md) to generate model and blockstate JSON.
The 1.14 docs have API-name issues in some model pages; see the reference
document before copying code samples.