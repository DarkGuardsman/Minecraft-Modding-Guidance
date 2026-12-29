# Project structure

How a Forge 1.14 mod project is laid out and how to build and run it. Source:
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
pages Getting Started and Structuring Your Mod (read 2026-12-28).

## Start from the MDK

- Forge's documentation starts a project from the MDK (Mod Development Kit)
  source distribution. Only `build.gradle`, `gradlew.bat`, `gradlew` and the
  `gradle` folder are described as strictly necessary and reusable between
  projects.
- Do not edit the `buildscript {}` block of the MDK `build.gradle`; the
  documentation says ForgeGradle needs its default text. Edit below the
  marker comment instead.
- Replace every `examplemod` in the run configurations with your mod id.
- For build file details in this repository, see
  [build.gradle](../build-gradle.md) and [Java 8 and Gradle](java-gradle.md).

## Gradle tasks named by the documentation

- `gradlew build`: builds the mod jar into `build/libs`.
- `gradlew runClient`: launches Minecraft with your mod.
- `gradlew runServer`: launches a dedicated server with its GUI.
- `genIntellijRuns`: generates IntelliJ IDEA run configurations and downloads
  game assets.
- `genEclipseRuns`: generates Eclipse launch configurations and downloads game
  assets.

The documentation advises testing in a dedicated server environment if the mod
is meant to run there. See [Sides](sides.md) for why.

After changing `build.gradle`, refresh the Gradle project in the IDE so the
change takes effect (Getting Started page).

## `mods.toml`

- Location: `src/main/resources/META-INF/mods.toml`.
- Format: TOML. The MDK example file has comments for each field.
- `modLoader` is `javafml` for regular `@Mod` mods. `loaderVersion` is a Maven
  version range matched against the Forge version; read the MDK example for the
  value that fits your Forge build.
- Per-mod mandatory properties: `modid`, `version`, `displayName`,
  `description`. Optional: `updateJSONURL`, `displayURL`, `logoFile`,
  `credits`, `authors`, `dependencies`.
- `logoFile` must be in the root resource folder, not a subfolder.
- The default Gradle configuration replaces `${file.jarVersion}` with the
  project version only inside `mods.toml`.
- One file can describe several mods.

## Mod entry point

- Annotate the main class with `@Mod`. Its value must match a `modid` in
  `mods.toml`.

## Packages and class names

The documentation recommends, and calls only a suggestion:

- A unique top-level package. Use a domain you own, or your name or the mod
  name if you do not own one.
- Sub-packages such as `common` for code that runs on both sides (items,
  blocks, tile entities) and `client` for client-only code (GUIs, renderers).
- Class names that end with the kind of object, for example `PowerRingItem`,
  `NotDirtBlock`, `SuperChewerTile`.

Related: [Project setup](../../project-setup.md) for loader-independent layout
rules.
