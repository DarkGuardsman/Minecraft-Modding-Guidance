# Minecraft modding guidance

Modding knowledge that is not universal. Pages are grouped by mod loader and
Minecraft version: `minecraft/{loader}/{version}`.

| Page or folder                         | Covers                                                                                                                                                       |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [project-setup.md](project-setup.md)   | Setup practices for any loader, such as one registration class per content category, treating `/api` code as public, persisted data, and version differences |
| [mcp-ui-testing.md](mcp-ui-testing.md) | Letting an agent drive a development client through Minecraft Mod MCP: safety, verifying each action, and UI playbooks                                       |
| [forge](forge/README.md)               | Forge primary sources (official docs and source code), `build.gradle` setup, and version index                                                               |
| [forge/1.14](forge/1.14/README.md)     | Forge for Minecraft 1.14: containers, registries, testing, and running Gradle on Java 8                                                                      |

The folder layout used for the Forge clones and mod projects on disk is in
[workspace-layout.md](workspace-layout.md).

Class and method names differ between Minecraft versions and mapping sets.
Confirm that a name exists in the version the project targets before using it,
and do not copy code from another version's branch unchecked.

General guidance that does not depend on Minecraft lives under
[development](../development/README.md).
