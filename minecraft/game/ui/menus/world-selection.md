# World selection

`Select World` lists your saved worlds. Reach it with `Singleplayer` on the
[main menu](main-menu.md).

![World selection screen](../images/world-selection.png)

## Parts

| Part       | Label                        | Type                                                | Clickable states                   | Leads to / effect                                               |
| ---------- | ---------------------------- | --------------------------------------------------- | ---------------------------------- | --------------------------------------------------------------- |
| Search     | narrated `search for worlds` | [text field](../components/text-field.md)           | Enabled; focused on open           | Filters by world name or folder name                            |
| World list | one row per world            | [scrollable list](../components/scrollable-list.md) | Rows selectable                    | See row contents below                                          |
| Play       | `Play Selected World`        | [button](../components/button.md)                   | Disabled until a world is selected | [Loads the world](loading-screens.md), or asks first            |
| Create     | `Create New World`           | button                                              | Enabled                            | [Create world](create-world.md)                                 |
| Edit       | `Edit`                       | button                                              | Disabled until selected            | [Edit world](edit-world.md)                                     |
| Delete     | `Delete`                     | button                                              | Disabled until selected            | [Delete confirmation](confirmation-dialogs.md)                  |
| Re-create  | `Re-Create`                  | button                                              | Disabled until selected            | [Create world](create-world.md), filled from the selected world |
| Cancel     | `Cancel`                     | button                                              | Enabled                            | [Main menu](main-menu.md)                                       |

Each row shows the world icon, its name, its folder name with the last played
date, and a line with the game mode (`Hardcore` in dark red), `Cheats` if on,
and `Version:`. Worlds in an old format show `Must be converted!`.

## Inputs

- Type to search. Escape goes to the main menu.
- Click a row to select it. Double-click it, or click its icon, to play.
- With the list focused (Tab), Up and Down move the selection.
- Enter or Space presses a focused button. Enter does not play the selected row
  from the search field.
- The mouse wheel scrolls; drag the scrollbar to move quickly.

## Tooltips, narration, overlays, and hidden elements

- Hovering a row draws a play arrow over its icon. A world from another version
  shows a warning icon there instead.
- Hovering that warning icon shows one of these [tooltips](../components/tooltip.md):
  saved in a newer version, or no longer supported.
- A world from a newer version asks `Do you really want to load this world?`
  with `Load Anyway` and `Cancel`.
- Customized worlds, and other worlds that need a backup, open a
  [backup prompt](confirmation-dialogs.md) first.
- `Re-Create` on a customized world warns that the terrain settings will be
  lost, with `Proceed` and `Cancel`.
- Selecting a row makes the narrator read the world's details.
- If the save folder cannot be read, an error screen titled
  `Unable to load worlds` appears.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`WorldSelectionScreen`, `WorldSelectionList`, and `en_us.json`.
