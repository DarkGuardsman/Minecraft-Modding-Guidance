# Forge 1.14

Guidance for mods built on Forge for Minecraft 1.14. Names such as
`mergeItemStack` and `RegistryObject` are specific to this version family and
its mappings; check them against your project's build files before relying on
them.

| Page                                                | Covers                                                                                            |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| [Access transformers](access-transformers.md)       | Visibility and `final` transformations configured in the mod build                                |
| [Blocks and items](blocks-and-items.md)             | Blocks, block states, interactions, items, and the block-item distinction                         |
| [Project structure](project-structure.md)           | MDK, Gradle tasks, `mods.toml`, `@Mod`, packages and class names                                  |
| [Sides](sides.md)                                   | Physical and logical client and server, side checks, one-sided mods                               |
| [Registering content](registering-content.md)       | `DeferredRegister`, register events, `RegistryObject`, `@ObjectHolder`, custom registries         |
| [Events and load stages](events-and-load-stages.md) | Event buses, handlers, cancelling, and the loading stages                                         |
| [Capabilities](capabilities.md)                     | Exposing, attaching, creating, persisting and syncing capabilities                                |
| [Data generation](data-generation.md)               | Generated client assets, server data, providers, and a source/documentation API conflict          |
| [Data packs and resources](data-packs.md)           | The `assets` and `data` resource domains and pack overrides                                       |
| [Debug profiler](debug-profiler.md)                 | Starting a profile and finding its output                                                         |
| [Entity data synchronization](entity-data-sync.md)  | Spawn-only data and changing entity data sent to clients                                          |
| [File locations](file-locations.md)                 | Resource, data, model, recipe, and `mods.toml` paths                                              |
| [Global loot modifiers](global-loot-modifiers.md)   | Data-driven loot modification and the 1.14 Forge implementation                                   |
| [Localization](localization.md)                     | Translation keys, language JSON, and server-to-client text                                        |
| [Models](models.md)                                 | Model resources, blockstate references, and item property overrides                               |
| [Particles](particles.md)                           | Particle types, factories, sidedness, and server-supplied particle data                           |
| [Recipes](recipes.md)                               | Data-pack recipes, ingredients, outputs, and a malformed official JSON example                    |
| [Networking](networking.md)                         | `SimpleChannel` setup, packet registration, handling and sending                                  |
| [Rendering](rendering.md)                           | Tile-entity and item-stack renderers and client-only registration                                 |
| [Containers](containers.md)                         | Container menu slot indexes, transfer ranges, avoiding magic numbers for slots, and screen layout |
| [Registries](registries.md)                         | Keeping registry lookups lazy and substitutable                                                   |
| [Sounds](sounds.md)                                 | Sound resources, sound events, and logical-side playback                                          |
| [Tile entities](tile-entities.md)                   | Registration, persistence, ticking, and client synchronization                                    |
| [Testing](testing.md)                               | Testing menus, recipes, and registries with a lightweight in-process Minecraft test library       |
| [Update checker](update-checker.md)                 | Opt-in update metadata and status retrieval                                                       |
| [User interface code](ui/README.md)                 | Screen, widget, container and overlay classes, input, and testing notes                           |
| [Versioning](versioning.md)                         | The version-numbering scheme proposed by the 1.14 documentation                                   |
| [World saved data](world-saved-data.md)             | Per-dimension and shared world data persistence                                                   |
| [Java 8 and Gradle](java-gradle.md)                 | Which JVM runs Gradle, and how to confirm it                                                      |
| [Coverage gaps](coverage-gaps.md)                   | Official topics not yet summarized here, and unverified statements                                |

Build: Forge for Minecraft 1.14 runs on Java 8, so set the toolchain to 8 as
described in [build.gradle](../build-gradle.md).

Related general guidance:

- [Project setup](../../project-setup.md)
- [Java](../../../../development/java/README.md)
- [Testing](../../../../development/testing/README.md)
- [JUnit 5](../../../../development/junit5/README.md)
