# Particles

Forge's 1.14 particle guide separates the registered particle type, its data,
the client renderer, and the factory that creates particles. Source:
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Particles (read 2026-12-29).

- Particle rendering and particle factories are client-side.
- Use a simple particle type when a particle has no per-instance data; use
  serialized particle data when the server must provide changing values such as
  color or other parameters.
- Register particle types as registry entries. Register factories during
  `ParticleFactoryRegisterEvent` on the client.
- The documentation distinguishes client-created particles from server-spawned
  particles. Choose the side based on whether the effect must be visible to
  remote players.

Do not access client-only particle classes from common code that can run on a
dedicated server; see [Sides](sides.md).