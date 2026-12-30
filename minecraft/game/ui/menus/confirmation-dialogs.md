# Confirmation dialogs

Full screens that ask you to confirm an action or acknowledge an error. Each has
a title, a message, and [buttons](../components/button.md).

![Confirmation dialogs](../images/confirmation-dialogs.png)

## Parts

All buttons are enabled when shown.

| Dialog                                                        | Buttons                                               | Opened from                                                                    | Effect of the first button       |
| ------------------------------------------------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------------ | -------------------------------- |
| `Are you sure you want to delete this world?`                 | `Delete`, `Cancel`                                    | [World selection](world-selection.md), demo reset on [main menu](main-menu.md) | Permanently deletes the world    |
| `Are you sure you want to remove this server?`                | `Delete`, `Cancel`                                    | [Server list](multiplayer.md)                                                  | Removes the entry                |
| `Do you really want to load this world?` (newer version)      | `Load Anyway`, `Cancel`                               | World selection                                                                | Loads the world                  |
| Backup prompt                                                 | `Backup and load`, `I know what I'm doing!`, `Cancel` | World selection, [Optimize world](optimize-world.md)                           | Backs up, then continues         |
| `Customized worlds are no longer supported` (re-create)       | `Proceed`, `Cancel`                                   | World selection                                                                | [Create world](create-world.md)  |
| `Lock World Difficulty`                                       | `Yes`, `No`                                           | [Options](options.md)                                                          | Locks the difficulty permanently |
| `Are you sure you want to load this resource pack?`           | `Yes`, `No`                                           | [Resource packs](resource-packs.md)                                            | Activates the pack               |
| Server resource pack prompt                                   | Unverified                                            | Joining a server set to `Prompt`                                               | Unverified                       |
| `Are you sure you want to open the following website?`        | `Yes`, `Copy to Clipboard`, `No`                      | Chat and text links                                                            | Opens the link                   |
| `Do you want to open this link or copy it to your clipboard?` | `Open in browser`, `Copy to Clipboard`, `Cancel`      | Graphics warning on main menu                                                  | Opens the link                   |
| Error alerts, such as `An error occured!`                     | `Back`                                                | World selection                                                                | Returns to the list              |
| `Unable to load worlds`                                       | `Cancel`                                              | World selection                                                                | [Main menu](main-menu.md)        |

The first link dialog also warns
`Never open links from people that you don't trust!`. The backup prompt for
world loading has no checkbox; the one for optimizing has
`Erase cached data` ([checkbox](../components/checkbox.md)).

The server pack message reads
`This server recommends the use of a custom resource pack.`

## Inputs

- Tab moves the focus; Enter or Space presses the focused button.
- On yes/no style dialogs, Escape acts as the cancel or `No` button.
- On the backup prompt, Escape returns to the previous screen.
- On `Back` alerts, Escape closes to the title screen or the game.
- On `Unable to load worlds`, Escape does nothing.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. Yes/no dialogs narrate the title and message.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ConfirmScreen`, `ConfirmBackupScreen`, `ConfirmOpenLinkScreen`, `AlertScreen`,
`ErrorScreen`, the screens that open them, and `en_us.json`.
