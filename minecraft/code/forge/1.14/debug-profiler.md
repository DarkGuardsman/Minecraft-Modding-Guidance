# Debug profiler

The Forge 1.14 documentation describes Minecraft's debug profiler as a way to
identify time-consuming code paths. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Debug Profiler (read 2026-12-29).

- Run `/debug start` to begin profiling and `/debug stop` to finish.
- The documentation says the result is written under the `debug` directory in
  the run directory, with a timestamped `profile-results-...txt` filename.
- Entity and tile-entity work appears only when those code paths are reached;
  create the relevant entities or tile entities during the profiling interval.
- The profiler has built-in sections for entities and tile entities. The page
  describes adding named profiler sections around other code for investigation.