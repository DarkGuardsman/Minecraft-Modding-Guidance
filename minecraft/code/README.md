# Minecraft code guidance

Code and modding knowledge that is not universal. Version-specific pages are
grouped by mod loader and Minecraft version:
`minecraft/code/{loader}/{version}`. Player-facing information about the game
lives under [game](../game/README.md).

| Page or folder                         | Covers                                                                                                                                                       |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [project-setup.md](project-setup.md)   | Setup practices for any loader, such as one registration class per content category, treating `/api` code as public, persisted data, and version differences |
| [mcp-ui-testing.md](mcp-ui-testing.md) | Letting an agent drive a development client through Minecraft Mod MCP: safety, verifying each action, and UI playbooks                                       |
| [forge](forge/README.md)               | Forge primary sources (official docs and source code), `build.gradle` setup, and version index                                                               |
| [forge/1.14](forge/1.14/README.md)     | Forge for Minecraft 1.14: content, data packs, rendering, networking, persistence, and testing                                                              |

The folder layout used for the Forge clones and mod projects on disk is in
[workspace-layout.md](workspace-layout.md).

Class and method names differ between Minecraft versions and mapping sets.
Confirm that a name exists in the version the project targets before using it,
and do not copy code from another version's branch unchecked.

General guidance that does not depend on Minecraft lives under
[development](../../development/README.md).
