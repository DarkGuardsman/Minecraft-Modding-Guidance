# Language

Chooses the game language. Press the globe button on the
[main menu](main-menu.md) or `Language...` on [Options](options.md).

![Language screen](../images/language.png)

## Parts

| Part          | Label                                              | Type                                                | Clickable states                            | Leads to / effect                      |
| ------------- | -------------------------------------------------- | --------------------------------------------------- | ------------------------------------------- | -------------------------------------- |
| Language list | one name per language                              | [scrollable list](../components/scrollable-list.md) | Current one selected and scrolled into view | Selects a language                     |
| Warning       | `(Language translations may not be 100% accurate)` | text                                                | Not clickable                               | None                                   |
| Unicode font  | `Force Unicode Font:`                              | [cycle button](../components/cycle-button.md)       | ON, OFF                                     | Applies immediately                    |
| Done          | `Done`                                             | [button](../components/button.md)                   | Enabled                                     | Applies the selection; previous screen |

## Inputs

- Click a language to select it. Double-click does not apply it; press `Done`.
- With the list focused, Up and Down move the selection.
- The mouse wheel scrolls.
- Escape leaves without applying the selected language, to the title screen or
  the game.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. Selecting a language narrates it.
- Changing the language reloads resources.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`LanguageScreen` and `en_us.json`.
