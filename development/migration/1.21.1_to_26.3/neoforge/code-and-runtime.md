# Code and runtime

- Migrate against the source mappings selected by the target MDK. Separate
  mapping/name changes from removed APIs, signature changes, and behavior
  changes.
- Search imports, overrides, and call sites for old symbols named in the
  [versioned API checkpoints](api-changes.md). For each used symbol, inspect
  both old and new implementations and update callers and implementations
  together.
- Recheck registry access, recipe lookups, event buses, lifecycle state,
  runtime dependencies, transfer capabilities, and rendering hooks in their
  relevant target version. Do not infer server-side safety from client
  compilation.
- At 1.21.4, check both data-generation event types and both Gradle run types.
  At 1.21.5, check common/client package boundaries and dedicated-server class
  loading.
- At 1.21.9, review uses of FML loader state, runtime classpaths, item/fluid/
  energy transfer handlers, render-state extraction/submission, outline
  events, and key-mapping category registration.
- For 26.1 and later, use the exact MDK's Java and Gradle toolchain, build
  plugin, and official source names. Verify integrations, mixins, access
  transformers, coremods, and third-party libraries independently.
- Launch a development client and dedicated server after each staged upgrade.
  Inspect startup, data reload, registration, and shutdown logs for errors.
