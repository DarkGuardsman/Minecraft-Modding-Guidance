# Mod loading errors (Forge only)

Appears after startup when mods report loading errors or warnings.

No screenshot yet: this screen needs a mod that fails to load.

## Parts

| Part         | Label                                                              | Type                                                | Clickable states                           | Leads to / effect         |
| ------------ | ------------------------------------------------------------------ | --------------------------------------------------- | ------------------------------------------ | ------------------------- |
| Header       | `Error loading mods` or `Warning while loading mods`, with a count | text                                                | Not clickable                              | None                      |
| Message list | one entry per problem, errors first                                | [scrollable list](../components/scrollable-list.md) | Read only                                  | None                      |
| Mods folder  | `Open Mods Folder`                                                 | [button](../components/button.md)                   | Enabled                                    | Opens the folder          |
| Log          | `Open latest.log`                                                  | button                                              | Enabled                                    | Opens the log file        |
| Continue     | `Proceed to main menu`                                             | button                                              | Only when there are warnings and no errors | [Main menu](main-menu.md) |

With errors, there is no way to continue: fix the mods and restart the game.

## Inputs

- The mouse wheel scrolls the messages; Up and Down move in the focused list.
- Tab moves the focus; Enter or Space presses a focused button.
- Escape does nothing.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. Each message shows at most two lines; open the log for
  the full text.
- The warning header's count is filled from the number of errors in the source,
  so it can read wrongly. Unverified on screen.
- Forge has a setting that hides the warnings screen; warnings are then only
  logged.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`LoadingErrorScreen`, `ClientModLoader`, and the Forge language file.
