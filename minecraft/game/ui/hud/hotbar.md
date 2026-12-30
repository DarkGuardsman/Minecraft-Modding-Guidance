# Hotbar

The hotbar is the row of nine slots at the bottom center of the screen. It is
shown in every game mode except Spectator, which has the
[spectator menu](../in-game/spectator-menu.md) instead.

![Hotbar](../images/hotbar.png)

## Parts

| Part             | Label      | Clickable states                                                | Leads to / effect                                |
| ---------------- | ---------- | --------------------------------------------------------------- | ------------------------------------------------ |
| Nine slots       | Item icons | Not clickable; hidden by `F1`                                   | Your quick-access items                          |
| Selection frame  | None       | Not clickable                                                   | Marks the held slot                              |
| Off-hand slot    | Item icon  | Not clickable; shown when the off hand holds an item            | On the side opposite your main hand              |
| Held item name   | Item name  | Not clickable; appears for about two seconds after a change     | Fades out; italic if renamed, colored by rarity  |
| Attack indicator | None       | Not clickable; when set to "Hotbar" and an attack is recharging | Fills as the attack recharges, beside the hotbar |

Unverified: the drawing of item counts and durability bars on slots, which is
done by item rendering code that was not read.

## Inputs

| Input        | Effect                                                   |
| ------------ | -------------------------------------------------------- |
| `1` to `9`   | Selects a slot                                           |
| Mouse wheel  | Changes the selected slot                                |
| Middle click | Pick block                                               |
| `Q`          | Drops one of the held item; `Ctrl` + `Q` drops the stack |
| `F`          | Swaps the items in your main hand and off hand           |
| `E`          | Opens the inventory                                      |
| `C` + number | Creative mode: saves the hotbar to that toolbar slot     |
| `X` + number | Creative mode: loads that saved toolbar                  |
| `F1`         | Hides or shows the HUD                                   |

Keys are the defaults and can be changed in
[Options](../menus/options.md).

## Tooltips, overlays, and hidden elements

- There are no hover tooltips; the mouse pointer is not shown while playing.
- The attack indicator setting is in the video settings under
  [Options](../menus/options.md). See also [Crosshair](crosshair.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`IngameGui`, `Minecraft`, `MouseHelper`, `GameSettings`, and
`VideoSettingsScreen`.
