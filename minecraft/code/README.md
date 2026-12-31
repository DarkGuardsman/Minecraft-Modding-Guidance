# Minecraft code guidance

Code and modding knowledge that is not universal. Version-specific pages are
grouped by mod loader and Minecraft version:
`minecraft/code/{loader}/{version}`. Player-facing information about the game
lives under [game](../game/README.md).

- [Project setup](project-setup.md): shared practices for setting up a mod.
- [Minecraft MCP UI testing](mcp-ui-testing.md): safe development-client
  testing and UI playbooks.
- [Forge](forge/README.md): primary sources, build setup, and version index.
- [Forge 1.14](forge/1.14/README.md): content, data packs, rendering,
  networking, persistence, and tests.
- [NeoForge](neoforge/README.md): primary sources, setup, and version index.

The folder layout used for the Forge clones and mod projects on disk is in
[workspace-layout.md](workspace-layout.md).

Class and method names differ between Minecraft versions and mapping sets.
Confirm that a name exists in the version the project targets before using it,
and do not copy code from another version's branch unchecked.

General guidance that does not depend on Minecraft lives under
[development](../../development/README.md).
