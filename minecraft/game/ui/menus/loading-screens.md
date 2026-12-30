# Loading screens

Screens that appear while the game loads, saves, or changes worlds. You do not
open them yourself.

![Loading screens](../images/loading-screens.png)

## Parts

| Screen                    | Label                                                        | Type                              | Clickable states  | Leads to / effect                                          |
| ------------------------- | ------------------------------------------------------------ | --------------------------------- | ----------------- | ---------------------------------------------------------- |
| Game and resource loading | Mojang logo and a progress bar                               | overlay                           | Nothing clickable | Shown at startup and when resources reload                 |
| World generation          | percentage and a colored chunk map                           | progress                          | Nothing clickable | The world                                                  |
| Terrain                   | `Loading terrain...`                                         | dirt background text              | Nothing clickable | The world                                                  |
| Saving                    | `Saving world`                                               | dirt background text              | Nothing clickable | [Main menu](main-menu.md) or [server list](multiplayer.md) |
| Working                   | a title and a stage with percentage                          | progress text                     | Nothing clickable | The next screen                                            |
| Out of memory             | `Out of memory!` with an explanation; `Back to title screen` | [button](../components/button.md) | Enabled           | [Main menu](main-menu.md)                                  |
| Out of memory             | `Quit Game`                                                  | button                            | Enabled           | Closes the game                                            |

Unverified: the exact destination after `Saving world` in each case. Leaving a
world starts from the [pause menu](../in-game/pause-menu.md).

## Inputs

- Escape does not close the world generation, terrain, saving, working, or out
  of memory screens.
- On the out of memory screen, Tab moves the focus and Enter or Space presses.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- During world generation the narrator reads `Loading: <percent>` about every
  two seconds, then `Done`.
- Each chunk map color stands for a generation stage; a white square is done.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ResourceLoadProgressGui`, `WorldLoadProgressScreen`, `DownloadTerrainScreen`,
`DirtMessageScreen`, `WorkingScreen`, `MemoryErrorScreen`, `Minecraft`, and
`en_us.json`.
