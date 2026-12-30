# Furnace, blast furnace and smoker

Three cooking blocks that share one screen layout. Right click the block to open
it. The title reads "Furnace", "Blast Furnace" or "Smoker".

![The furnace screen](../images/furnace.png)

## Differences

| Block         | Cooks            | Fuel lasts            |
| ------------- | ---------------- | --------------------- |
| Furnace       | Smelting recipes | Full burn time        |
| Blast furnace | Blasting recipes | Half the furnace time |
| Smoker        | Smoking recipes  | Half the furnace time |

## Parts

| Part               | Name/label | Count and layout       | Accepts / clickable states                  | What it does or leads to                              |
| ------------------ | ---------- | ---------------------- | ------------------------------------------- | ----------------------------------------------------- |
| Input slot         | No label   | 1, top left            | Any item                                    | The item to cook                                      |
| Fuel slot          | No label   | 1, below the input     | Fuel, or one empty bucket                   | Powers cooking                                        |
| Result slot        | No label   | 1, right               | Output only                                 | Take the cooked items and earned experience           |
| Flame gauge        | Flame      | Between input and fuel | Not clickable; shown while burning          | Shows how much of the current fuel is left            |
| Progress arrow     | Arrow      | Middle                 | Not clickable                               | Fills as the item cooks                               |
| Recipe book button | Book icon  | 1                      | Left click                                  | Opens the [recipe book](../components/recipe-book.md) |
| Player storage     | Inventory  | 27 main + 9 hotbar     | Any item; see [Slot](../components/slot.md) | Your items                                            |

### Example fuels (furnace burn time)

| Fuel                 | Seconds |
| -------------------- | ------- |
| Lava bucket          | 1000    |
| Block of coal        | 800     |
| Dried kelp block     | 200     |
| Blaze rod            | 120     |
| Coal, charcoal       | 80      |
| Logs, planks, chests | 15      |
| Wooden tools         | 10      |
| Stick, sapling, bowl | 5       |

Seconds are the game's burn times at 20 game ticks per second. Other wooden
items and some others also burn.

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                           | Effect                                                          |
| ------------------------------- | --------------------------------------------------------------- |
| Shift + click the result        | Moves the result to your inventory                              |
| Shift + click the input or fuel | Moves the stack to your inventory                               |
| Shift + click an inventory item | Cookable items go to input, otherwise fuels go to the fuel slot |
| Shift + click any other item    | Moves between the main rows and the hotbar                      |
| E or Escape                     | Closes the screen (see the recipe book page while searching)    |

"Cookable" means cookable by this block. The mouse wheel does nothing.

## Tooltips, overlays, and hidden states

- Item tooltips are described in [Slot](../components/slot.md). The flame and
  arrow have none.
- A recipe chosen without enough ingredients appears as a ghost recipe.
- Items stay in the block after you close the screen.
- A renamed block shows its custom name as the title.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`AbstractFurnaceScreen`, `AbstractFurnaceContainer`, `FurnaceFuelSlot`,
`FurnaceResultSlot`, `AbstractFurnaceTileEntity`, `BlastFurnaceTileEntity`,
`SmokerTileEntity`; English language file for titles.
