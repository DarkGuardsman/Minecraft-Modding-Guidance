# Mods list (Forge only)

`Mods` lists the installed mods and their details. Press `Mods` on the
[main menu](main-menu.md).

![Forge mods list](../images/forge-mod-list.png)

## Parts

| Part          | Label                                                                                                     | Type                                                | Clickable states                                       | Leads to / effect                           |
| ------------- | --------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | ------------------------------------------------------ | ------------------------------------------- |
| Sort buttons  | `Off`, `A-Z`, `Z-A`                                                                                       | [buttons](../components/button.md)                  | The active order is disabled                           | Sorts the list                              |
| Mod list      | name and version                                                                                          | [scrollable list](../components/scrollable-list.md) | Rows toggle selection                                  | Shows details                               |
| Details panel | logo, name, version, ID and state, credits, authors, homepage, child mods, update, description, changelog | scrolling panel                                     | Links clickable                                        | [Open link prompt](confirmation-dialogs.md) |
| Search        | `Search`                                                                                                  | [text field](../components/text-field.md)           | Enabled                                                | Filters by mod name                         |
| Config        | `Config`                                                                                                  | button                                              | Disabled unless the selected mod has a settings screen | The mod's settings screen                   |
| Folder        | `Open Mods Folder`                                                                                        | button                                              | Enabled                                                | Opens the folder                            |
| Done          | `Done`                                                                                                    | button                                              | Enabled                                                | [Main menu](main-menu.md)                   |

Details appear only if the mod provides them.

## Inputs

- Click a mod to select it; click it again to clear the selection.
- The mouse wheel scrolls the list or the details panel under the pointer.
- Tab moves the focus; Enter or Space presses a focused button.
- Escape closes to the title screen.

## Tooltips, narration, overlays, and hidden elements

- A mod with an update check result shows a small icon.
- Text in the details panel can carry clickable links.
- Unverified: whether links show hover text here.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`GuiModList`, `GuiSlotModList`, and the Forge language file.
