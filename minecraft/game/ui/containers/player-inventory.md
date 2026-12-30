# Player inventory

Your own storage, armor and small crafting grid. Press E (the inventory key) in
survival or adventure mode. In creative mode the same key opens the
[creative inventory](creative-inventory.md), and while riding a horse-type
animal it opens the [horse inventory](horse-inventory.md).

![The survival player inventory](../images/player-inventory.png)

## Parts

| Part                | Name/label        | Count and layout           | Accepts / clickable states                  | What it does or leads to                              |
| ------------------- | ----------------- | -------------------------- | ------------------------------------------- | ----------------------------------------------------- |
| Player storage      | No label          | 27 main (3 x 9) + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items; the hotbar is also shown during play      |
| Armor slots         | Faded armor icons | 4 in a column              | One matching wearable item each             | Equips head, chest, legs, feet                        |
| Offhand slot        | Faded shield icon | 1, beside the player model | Any item                                    | The item held in the other hand                       |
| Crafting grid       | "Crafting"        | 4 slots (2 x 2)            | Any item                                    | Makes small recipes                                   |
| Crafting result     | No label          | 1, right of the grid       | Output only                                 | Take the crafted item                                 |
| Player model        | No label          | 1                          | Not clickable                               | Shows your gear; turns toward the pointer             |
| Recipe book button  | Book icon         | 1                          | Left click                                  | Opens the [recipe book](../components/recipe-book.md) |
| Active effects list | Effect names      | Left of the window         | Not clickable                               | Shows active status effects and time left             |

## Inputs

All slot clicks, drags, double clicks, number keys and drop keys work as
described in [Slot](../components/slot.md). Differences on this screen:

| Input                          | Effect                                                        |
| ------------------------------ | ------------------------------------------------------------- |
| Shift + click the result       | Crafts repeatedly while ingredients and room last             |
| Shift + click the grid         | Moves the stack to your storage                               |
| Shift + click worn armor       | Moves it to your storage                                      |
| Shift + click armor in storage | Equips it if that armor slot is empty                         |
| Shift + click a shield         | Moves it to the offhand slot if that slot is empty            |
| Shift + click other storage    | Moves between the main rows and the hotbar                    |
| Double left click              | Collects matching items; never takes from the crafting result |
| E or Escape                    | Closes the screen                                             |

The mouse wheel does nothing. Typing only applies to the recipe book search box.

## Tooltips, overlays, and hidden states

- Item tooltips are described in [Slot](../components/slot.md).
- Armor with Curse of Binding cannot be removed outside creative mode.
- Items left in the crafting grid return to your inventory when the screen
  closes; those that do not fit are dropped.
- Opening the recipe book moves the window to the right and hides the effects
  list. On a narrow window the book covers the inventory.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`InventoryScreen`, `PlayerContainer`, `DisplayEffectsScreen`, `Container`,
`ContainerScreen`, `Minecraft` (inventory key while riding).
