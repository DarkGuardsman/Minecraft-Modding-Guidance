# Preparation and build

The [Forge porting primer](../../../../references/forge-porting-primer-1.12-to-1.14.md)
recommends keeping a separate 1.12 workspace and cross-referencing old call
sites in the target vanilla code. Use that comparison instead of guessing at
replacements for removed methods.

## Establish a baseline

- Keep the working 1.12.2 branch or workspace unchanged while porting.
- Record the current build result and exercise the mod's main features in its
  supported environments. Keep this as the behavior to compare against.
- Inventory registrations, resources, configuration, client-only code,
  networking, world generation, and persistent data before changing them.

## Select and set up the target

- Pin the exact Minecraft, Forge, mappings, and Gradle wrapper versions in the
  build files. The maintained Forge source reference for branch `1.14.x` records
  a source commit whose build targets Minecraft 1.14.4; do not assume every
  `1.14.x` build has identical APIs. See
  [MinecraftForge source 1.14.x](../../../../references/minecraftforge-source-1.14.md)
  and [versions and branches](../../../../minecraft/code/project-setup.md#versions-and-branches).
- Start from the target Forge mod development kit structure and review its
  Gradle configuration, wrapper, and run configurations. See
  [Forge 1.14 project structure](../../../../minecraft/code/forge/1.14/project-structure.md).
- The repository's Forge 1.14 guidance records Java 8 for this version family.
  Check which JVM runs Gradle with `gradlew --version` and set the compile
  language level separately as described in
  [Java 8 and Gradle](../../../../minecraft/code/forge/1.14/java-gradle.md) and
  [Forge build setup](../../../../minecraft/code/forge/build-gradle.md).
- Move mod metadata from `mcmod.info` to
  `src/main/resources/META-INF/mods.toml`, then check the mod id, version,
  dependencies, and `@Mod` entry point against the target build. See
  [project structure](../../../../minecraft/code/forge/1.14/project-structure.md).

## Update mapped names deliberately

The primer calls out [MCP (Minecraft code)](../../../../terms/minecraft-code/mcp.md)
renames and recommends finding where an old vanilla method was called, then
comparing that call site in the target source. Confirm the mapping set configured
by the target build before applying IDE-assisted renames; do not treat a name
conversion as proof that the changed behavior is equivalent. The project's
build file is the authority for its mapping version.
