# Cartography table

Zooms out, copies and locks maps. Right click a cartography table to open the
screen, titled "Cartography Table".

![The cartography table screen](../images/cartography-table.png)

## Parts

| Part             | Name/label | Count and layout   | Accepts / clickable states                  | What it does or leads to       |
| ---------------- | ---------- | ------------------ | ------------------------------------------- | ------------------------------ |
| Map slot         | No label   | 1, top left        | A filled map                                | The map to change              |
| Material slot    | No label   | 1, bottom left     | Paper, empty map or glass pane              | Chooses the change             |
| Preview          | No label   | Center             | Not clickable                               | Pictures the expected result   |
| Cross over arrow | Red cross  | On the arrow       | Shown when the change is impossible         | Marks that nothing can be made |
| Result slot      | No label   | 1, right           | Output only                                 | Takes the new map              |
| Player storage   | Inventory  | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items                     |

| Material   | Result                                                          |
| ---------- | --------------------------------------------------------------- |
| Paper      | Zoomed-out map; not for locked maps or maps at the largest zoom |
| Empty map  | Two copies of the map                                           |
| Glass pane | Locked copy that no longer updates; not for locked maps         |

## Inputs

See [Slot](../components/slot.md) for clicks, drags and number keys.

| Input                      | Effect                                          |
| -------------------------- | ----------------------------------------------- |
| Take the result            | Uses one map and one material                   |
| Shift + click the result   | Moves the result to your inventory              |
| Shift + click a filled map | Moves it to the map slot                        |
| Shift + click a material   | Moves it to the material slot                   |
| Shift + click another item | Moves between the main rows and the hotbar      |
| Double left click          | Does not collect matching stacks on this screen |
| E or Escape                | Closes the screen                               |

The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- Only item tooltips appear.
- Closing returns the two inputs to your inventory, or drops what does not fit.
- The screen is usable only within 8 blocks of the table.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`CartographyTableScreen`, `CartographyContainer`; English language file for the
title.
