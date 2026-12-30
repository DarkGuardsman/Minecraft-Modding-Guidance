# Crafting table

A 3 x 3 crafting screen, titled "Crafting". Right click a crafting table block
to open it.

![The crafting table screen](../images/crafting-table.png)

## Parts

| Part               | Name/label | Count and layout   | Accepts / clickable states                  | What it does or leads to                              |
| ------------------ | ---------- | ------------------ | ------------------------------------------- | ----------------------------------------------------- |
| Crafting grid      | "Crafting" | 9 slots (3 x 3)    | Any item                                    | The recipe ingredients                                |
| Result slot        | No label   | 1                  | Output only                                 | Take the crafted item                                 |
| Recipe book button | Book icon  | 1                  | Left click                                  | Opens the [recipe book](../components/recipe-book.md) |
| Player storage     | Inventory  | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items                                            |

## Inputs

See [Slot](../components/slot.md) for clicks, drags, number keys and drop keys.

| Input                     | Effect                                                   |
| ------------------------- | -------------------------------------------------------- |
| Shift + click the result  | Crafts repeatedly while ingredients and room last        |
| Shift + click a grid slot | Moves the stack to your storage                          |
| Shift + click storage     | Moves between the main rows and the hotbar, not the grid |
| Double left click         | Collects matching items; never takes from the result     |
| E or Escape               | Closes the screen                                        |

The mouse wheel does nothing. Typing only applies to the recipe book search box.

## Tooltips, overlays, and hidden states

- Item tooltips are described in [Slot](../components/slot.md).
- The result slot stays empty when the grid matches no recipe.
- Closing returns the grid items to your inventory; those that do not fit are
  dropped.
- The screen is usable only within 8 blocks of the table.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`CraftingScreen`, `WorkbenchContainer`, `Container`, `ContainerScreen`.
