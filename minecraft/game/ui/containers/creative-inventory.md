# Creative inventory

A catalogue of items with unlimited supply, plus your own inventory. Press E
(the inventory key) in creative mode. The window title follows the selected tab.

![The creative inventory](../images/creative-inventory.png)

## Parts

| Part              | Name/label                                                           | Count and layout       | Accepts / clickable states                  | What it does or leads to               |
| ----------------- | -------------------------------------------------------------------- | ---------------------- | ------------------------------------------- | -------------------------------------- |
| Top tabs, left    | "Building Blocks", "Decoration Blocks", "Redstone", "Transportation" | 4                      | Left click                                  | Shows that category                    |
| Top tabs, right   | "Saved Toolbars", "Search Items"                                     | 2                      | Left click                                  | Saved hotbars; all items with search   |
| Bottom tabs, left | "Miscellaneous", "Foodstuffs", "Tools", "Combat", "Brewing"          | 5                      | Left click                                  | Shows that category                    |
| Bottom tab, right | "Survival Inventory"                                                 | 1                      | Left click                                  | Your inventory (see below)             |
| Item grid         | No label                                                             | 45 cells (5 rows x 9)  | Unlimited source of items                   | Copies items onto the cursor or hotbar |
| Scroll bar        | No label                                                             | Right side             | Greyed out when there is nothing to scroll  | Scrolls the grid                       |
| Search box        | No label                                                             | Top, on the search tab | Typing, up to 50 characters                 | Filters the grid                       |
| Hotbar            | No label                                                             | 9 slots                | Any item; see [Slot](../components/slot.md) | Your hotbar                            |
| Tab page buttons  | `<` `>` and a page number                                            | Above the tabs         | Only when mods add more than 12 tabs        | Changes the set of tabs                |

### Survival Inventory tab

| Part           | Name/label     | Count and layout   | Accepts / clickable states                  | What it does or leads to |
| -------------- | -------------- | ------------------ | ------------------------------------------- | ------------------------ |
| Player storage | No label       | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items               |
| Armor slots    | No label       | 4, in 2 x 2        | One matching wearable item each             | Equips armor             |
| Offhand slot   | No label       | 1                  | Any item                                    | Offhand item             |
| Player model   | No label       | 1                  | Not clickable                               | Shows your gear          |
| Destroy slot   | "Destroy Item" | 1, bottom right    | Takes any carried stack                     | Deletes items            |

This tab has no crafting grid.

## Inputs

### Item grid

| Input                                   | Effect                                |
| --------------------------------------- | ------------------------------------- |
| Left or right click, empty cursor       | Picks up one item                     |
| Shift + click or middle click           | Picks up a full stack                 |
| Left click the same item while carrying | Adds one to the cursor stack          |
| Shift + left click the same item        | Fills the cursor stack                |
| Right click the same item               | Removes one from the cursor stack     |
| Left click another item or empty cell   | Deletes the cursor stack              |
| Right click another item or empty cell  | Deletes one from the cursor stack     |
| Number keys 1 to 9                      | Puts a full stack in that hotbar slot |
| Q / Ctrl + Q                            | Drops one item / a full stack         |

Items cannot be placed or dragged into the grid.

### Other controls

| Input                                  | Effect                                                      |
| -------------------------------------- | ----------------------------------------------------------- |
| Mouse wheel or dragging the scroll bar | Scrolls a list longer than 45 items                         |
| Shift + click a hotbar slot            | Clears it (on item tabs)                                    |
| Left click the destroy slot            | Deletes the cursor stack                                    |
| Shift + click the destroy slot         | Clears the whole inventory, including armor and offhand     |
| T (chat key) on a tab without search   | Opens "Search Items"                                        |
| Typing on "Search Items"               | Searches item names and tooltip text                        |
| Typing `#` then text                   | Searches item tags                                          |
| Click outside the window               | Left drops the cursor stack; right drops one                |
| Escape                                 | Closes the screen                                           |
| E                                      | Closes the screen, except while the search box takes typing |

Other slot behavior is in [Slot](../components/slot.md).

## Tooltips, overlays, and hidden states

- Each tab shows its name when hovered. The destroy slot shows "Destroy Item".
- On "Search Items", item tooltips also list the item's category, and matching
  tags after a `#` search.
- "Saved Toolbars" shows up to nine saved hotbars, one per row. An unsaved row
  shows a paper item reading "Save toolbar with C+1" (with its own number) that
  cannot be taken.
- By default C + number saves the current hotbar and X + number restores it.
  After saving, a message reads "Item toolbar saved (restore with X+1)".
- Active status effects are listed left of the window.
- The last selected tab is shown when you reopen the screen.
- Leaving creative mode switches to the [player inventory](player-inventory.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`CreativeScreen`, `ItemGroup`, `GameSettings`, `Minecraft`,
`DisplayEffectsScreen`; English language file for tab names and messages.
