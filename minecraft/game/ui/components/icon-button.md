# Icon button

A small button that shows a picture instead of a text label. It has no visible
name, so it is easy to miss when listing a screen's controls.

![Icon buttons on the title screen](../images/icon-button.png)

## Examples

| Icon       | Where                                          | Effect                  |
| ---------- | ---------------------------------------------- | ----------------------- |
| Globe      | [Title screen](../menus/main-menu.md)          | Opens language settings |
| Person     | [Title screen](../menus/main-menu.md)          | Opens accessibility     |
| Padlock    | [Options](../menus/options.md) in a world      | Locks the difficulty    |
| Green book | [Inventory](../containers/player-inventory.md) | Shows the recipe book   |

## Inputs

Icon buttons take the same inputs as a [button](button.md). A hovered image
button swaps to its highlighted picture.

## Narration

The padlock is read as "Difficulty lock button" followed by "Locked" or
"Unlocked".

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ImageButton`, `LockIconButton`, `MainMenuScreen`, `OptionsScreen`,
`InventoryScreen`.
