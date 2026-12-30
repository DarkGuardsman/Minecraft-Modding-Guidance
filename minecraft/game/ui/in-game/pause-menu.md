# Pause menu

The pause menu opens when you press `Esc` while playing with no other screen
open. Its title is "Game Menu". In a single-player world that is not open to
LAN, the game pauses while the menu is open.

![Pause menu](../images/pause-menu.png)

## Parts

| Part            | Label                  | Clickable states                                                            | Leads to / effect                                                                                 |
| --------------- | ---------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Title           | Game Menu              | Not clickable                                                               | None                                                                                              |
| Resume button   | Back to Game           | Always                                                                      | Closes the menu                                                                                   |
| Button          | Advancements           | Always                                                                      | [Advancements](advancements.md)                                                                   |
| Button          | Statistics             | Always                                                                      | [Statistics](statistics.md)                                                                       |
| Button          | Give Feedback          | Always                                                                      | A [link confirmation](../menus/confirmation-dialogs.md), then the feedback page in your browser   |
| Button          | Report Bugs            | Always                                                                      | A [link confirmation](../menus/confirmation-dialogs.md), then the bug report page in your browser |
| Button          | Options...             | Always                                                                      | [Options](../menus/options.md)                                                                    |
| Button          | Open to LAN            | Enabled in single-player until the world is open to LAN; otherwise disabled | [Open to LAN](share-to-lan.md)                                                                    |
| Exit button     | Save and Quit to Title | Shown when your game runs the world. Disables after one click               | Saves (shows "Saving world") and returns to the [main menu](../menus/main-menu.md)                |
| Exit button     | Disconnect             | Shown instead when you are on a server                                      | Leaves the server for the multiplayer list, or for Realms if you were connected to Realms         |
| Pause-only view | Game paused            | Shown after `F3` + `Esc` when the game can pause                            | Only the title is shown, with no buttons and no darkened background                               |

All buttons are [buttons](../components/button.md).

## Inputs

- `Esc`: opens the menu; pressing it again closes the menu.
- `F3` + `Esc`: pauses without showing the buttons, in a single-player world
  that is not open to LAN. Otherwise it opens the full menu.
- Left click: activates a button.

## Tooltips, overlays, and hidden elements

- The full menu darkens the world behind it.
- This screen has no hover tooltips.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`IngameMenuScreen`, `Minecraft`, `KeyboardListener`, `Screen`, and `en_us.json`.
