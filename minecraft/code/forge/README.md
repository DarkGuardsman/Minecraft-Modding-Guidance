# Forge

Guidance for mods built on Forge. Version-specific pages live in a folder per
Minecraft version: `minecraft/code/forge/{version}`.

## Primary sources

Use these as the primary sources for Forge mod development:

| Source                                                                | Use it for                                                        |
| --------------------------------------------------------------------- | ----------------------------------------------------------------- |
| [Forge documentation](https://docs.minecraftforge.net)                | Official Forge documentation                                      |
| [Forge source code](https://github.com/minecraftforge/minecraftforge) | Official Forge source code, the final word on how the API behaves |

Both sources have errors and gaps, and they can differ from the guidance in this
repository. The documentation may lag behind the code, may describe a different
Minecraft version than the one you target, or may omit behavior entirely. When a
source and a page here disagree, do not silently pick one: follow the conflict
process in [AGENTS.md](../../../AGENTS.md#conflicting-guidance).

## Pages for every version

| Page                            | Covers                                                                             |
| ------------------------------- | ---------------------------------------------------------------------------------- |
| [build.gradle](build-gradle.md) | Always define the Java version with a toolchain, and what to do when it is missing |
| [Custom recipes](recipes.md)    | Keeping code-defined recipes decoupled from item registry entries                  |

General setup that is not Forge-specific is in
[Project setup](../project-setup.md).

## Versions

| Folder                 | Covers                                                                                                                                                        |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [1.14](1.14/README.md) | Forge for Minecraft 1.14: project setup, content, data, rendering, networking, persistence, testing, Java and Gradle, and source/documentation caveats |
