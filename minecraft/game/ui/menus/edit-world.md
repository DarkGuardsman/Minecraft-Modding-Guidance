# Edit world

`Edit World` renames, backs up, and maintains one world. Select a world in
[world selection](world-selection.md) and press `Edit`.

![Edit world screen](../images/edit-world.png)

## Parts

| Part           | Label                 | Type                                      | Clickable states                                 | Leads to / effect                                                            |
| -------------- | --------------------- | ----------------------------------------- | ------------------------------------------------ | ---------------------------------------------------------------------------- |
| Name           | `World Name`          | [text field](../components/text-field.md) | Editable; focused on open                        | New display name                                                             |
| Reset icon     | `Reset Icon`          | [button](../components/button.md)         | Disabled if the world has no icon, and after use | Deletes the icon                                                             |
| World folder   | `Open World Folder`   | button                                    | Enabled                                          | Opens it in your file manager                                                |
| Backup         | `Make Backup`         | button                                    | Enabled                                          | Makes a backup, shows a [toast](../components/toast.md), returns to the list |
| Backups folder | `Open Backups Folder` | button                                    | Enabled                                          | Opens it in your file manager                                                |
| Optimize       | `Optimize World`      | button                                    | Enabled                                          | [Optimize world](optimize-world.md)                                          |
| Save           | `Save`                | button                                    | Disabled while the name is blank                 | Renames; [world selection](world-selection.md)                               |
| Cancel         | `Cancel`              | button                                    | Enabled                                          | [World selection](world-selection.md)                                        |

## Inputs

- Escape goes to the title screen without renaming.
- Tab moves the focus; Enter or Space presses a focused button. Enter in the
  name field does not save.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- The backup toast reads `Backed up: <world>` with the size in MB, or
  `Backup failed` with the reason.
- `Reset Icon` takes effect at once, even if you then press `Cancel`.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`EditWorldScreen` and `en_us.json`.
