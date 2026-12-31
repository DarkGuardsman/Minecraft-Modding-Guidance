# Code and runtime

- Migrate Forge imports against the NeoForge source. A namespace replacement
  does not prove that the class, method, event, or behavior stayed the same.
- Review mod construction and event-bus acquisition against the target MDK.
  Update each registration and listener for the target bus and the 20.2
  EventBus semantics described in [API changes](api-changes.md).
- Recheck registry access and deferred entries against the selected 20.2
  build. If it contains the `20.2.59-beta` registry rework, migrate
  `IForgeRegistry`, `RegistryObject`, and registry lookups accordingly.
- Audit capabilities, networking, and third-party integrations separately.
  Do not assume changes announced for 1.20.3 or later exist in 1.20.2, or that
  a Forge-only dependency has a NeoForge implementation.
- Exercise client-only code in a dedicated server startup as well as a
  development client. Check logs for classloading, missing-mod, registration,
  and resource errors.
- If the project supports both Forge and NeoForge, keep their build and
  artifact targets explicit. Share loader-independent code only where it
  compiles and behaves correctly for both targets.
