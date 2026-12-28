# Forge 1.14

Guidance for mods built on Forge for Minecraft 1.14. Names such as
`mergeItemStack` and `RegistryObject` are specific to this version family and
its mappings; check them against your project's build files before relying on
them.

| Page                                | Covers                                                                                            |
| ----------------------------------- | ------------------------------------------------------------------------------------------------- |
| [Containers](containers.md)         | Container menu slot indexes, transfer ranges, avoiding magic numbers for slots, and screen layout |
| [Registries](registries.md)         | Keeping registry lookups lazy and substitutable                                                   |
| [Testing](testing.md)               | Testing menus, recipes, and registries with a lightweight in-process Minecraft test library       |
| [Java 8 and Gradle](java-gradle.md) | Which JVM runs Gradle, and how to confirm it                                                      |

Build: Forge for Minecraft 1.14 runs on Java 8, so set the toolchain to 8 as
described in [build.gradle](../build-gradle.md).

Related general guidance:

- [Project setup](../../project-setup.md)
- [Java](../../../development/java/README.md)
- [Testing](../../../development/testing/README.md)
- [JUnit 5](../../../development/junit5/README.md)
