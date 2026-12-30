# Controls

Key bindings and a link to mouse settings. Press `Controls...` on
[Options](options.md).

![Controls screen](../images/controls.png)

## Parts

| Part              | Label                                                                                                  | Type                                             | Clickable states                         | Leads to / effect                   |
| ----------------- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------ | ---------------------------------------- | ----------------------------------- |
| Mouse             | `Mouse Settings...`                                                                                    | [button](../components/button.md)                | Enabled                                  | [Mouse settings](mouse-settings.md) |
| Auto-jump         | `Auto-Jump:`                                                                                           | [cycle button](../components/cycle-button.md)    | ON, OFF                                  | Jump up blocks automatically        |
| Category headings | `Movement`, `Gameplay`, `Inventory`, `Creative Mode`, `Multiplayer`, `Game Interface`, `Miscellaneous` | text in [list](../components/scrollable-list.md) | Not clickable                            | None                                |
| Key button        | the bound key, one per action                                                                          | button                                           | Enabled                                  | Waits for a new key or mouse button |
| Row reset         | `Reset`                                                                                                | button                                           | Disabled when the binding is the default | Restores that binding               |
| Reset all         | `Reset Keys`                                                                                           | button                                           | Disabled when all are default            | Restores every binding              |
| Done              | `Done`                                                                                                 | button                                           | Enabled                                  | [Options](options.md)               |

Mods can add their own actions and categories.

## Inputs

- To rebind, click a key button, then press a key or any mouse button. The
  button shows `> key <` while waiting.
- Escape while waiting unbinds the action. Otherwise Escape closes to the title
  screen or the game.
- Forge only: holding Ctrl, Shift, or Alt while pressing a key binds the
  combination.
- The mouse wheel scrolls the list.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- A conflicting key is shown in red, or gold for a milder modifier conflict.
- The narrator reads which key each action is bound to.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ControlsScreen`, `KeyBindingList`, and `en_us.json`.
