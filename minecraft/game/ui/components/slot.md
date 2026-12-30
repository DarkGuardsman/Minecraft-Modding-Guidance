# Slot

A slot is a square cell on an item screen that holds one stack of items. This
page applies to every screen with slots, such as the
[player inventory](../containers/player-inventory.md) and the
[chest](../containers/chest.md).

![An item slot](../images/slot.png)

## Parts

| Part          | Name/label    | Count and layout        | Accepts / clickable states            | What it does or leads to              |
| ------------- | ------------- | ----------------------- | ------------------------------------- | ------------------------------------- |
| Slot square   | No label      | One cell                | Depends on the slot type (below)      | Holds one stack                       |
| Item icon     | Item          | Inside the square       | Present when the slot is filled       | Shows what the slot holds             |
| Stack number  | Count         | On the icon             | Shown for stacks of more than one     | Shows how many items are in the stack |
| Empty outline | Faded picture | Inside some empty slots | Armor, shield, loom and similar slots | Hints at what the slot takes          |
| Highlight     | No label      | Light overlay on hover  | The slot under the mouse pointer      | Marks the target of clicks and keys   |

A stack that the mouse pointer is carrying is called the cursor stack on this
page. It follows the pointer until it is placed or dropped.

### Slot types and restrictions

| Type        | What it accepts                                | Where it appears                               |
| ----------- | ---------------------------------------------- | ---------------------------------------------- |
| Storage     | Any item                                       | Player inventory, chests, dispensers, hoppers  |
| Shulker box | Any item except shulker boxes                  | [Shulker box](../containers/shulker-box.md)    |
| Armor       | One item that can be worn in that position     | [Inventory](../containers/player-inventory.md) |
| Input       | Any item or only certain items, set by screen  | Crafting, furnace, anvil and similar screens   |
| Fuel        | Fuel items, or one empty bucket                | [Furnaces](../containers/furnace.md)           |
| Payment     | Trade or beacon payment items                  | Villager trading, beacon                       |
| Output only | Nothing can be placed; items can only be taken | Crafting results and other results             |

- An armor piece with Curse of Binding cannot be taken out of its armor slot
  outside creative mode.
- Some slots hold only one item, such as armor slots, potion bottle slots, the
  enchanting item slot and the beacon payment slot.
- Items stack up to their own maximum. Stacks combine only when the item and its
  extra data (such as enchantments or a custom name) are the same.

### Common slot group sizes

| Group                    | Slots | Layout                  |
| ------------------------ | ----- | ----------------------- |
| Player main inventory    | 27    | 3 rows of 9             |
| Player hotbar            | 9     | 1 row of 9              |
| Armor                    | 4     | Head, chest, legs, feet |
| Offhand                  | 1     | Single slot             |
| Single chest, barrel     | 27    | 3 rows of 9             |
| Large chest              | 54    | 6 rows of 9             |
| Shulker box, ender chest | 27    | 3 rows of 9             |
| Dispenser, dropper       | 9     | 3 rows of 3             |
| Hopper                   | 5     | 1 row of 5              |
| Crafting grid, inventory | 4     | 2 rows of 2             |
| Crafting grid, table     | 9     | 3 rows of 3             |

## Inputs

The keys named are the default key bindings. "Drop", "pick block", "inventory"
and the hotbar keys can be changed in the controls settings.

| Input                                             | Effect                                                                            |
| ------------------------------------------------- | --------------------------------------------------------------------------------- |
| Left click, empty cursor                          | Picks up the whole stack                                                          |
| Right click, empty cursor                         | Picks up half the stack, rounded up                                               |
| Left click, carrying a stack                      | Places the whole stack, or as much as fits                                        |
| Right click, carrying a stack                     | Places one item                                                                   |
| Either click on a different item                  | Swaps the two stacks, if the slot takes the carried stack                         |
| Click an output slot while carrying the same item | Adds the result to the cursor stack, if all of it fits                            |
| Shift + click                                     | Moves the stack to another area; each screen page lists where                     |
| Left drag with a stack                            | Splits the stack evenly over the slots dragged across                             |
| Right drag with a stack                           | Places one item in each slot dragged across                                       |
| Press the other button during a drag              | Cancels the drag                                                                  |
| Double left click                                 | Collects matching items onto the cursor, up to a full stack; partial stacks first |
| Shift + double left click                         | Moves every matching stack from the same inventory                                |
| Number keys 1 to 9                                | Swaps the hovered slot with that hotbar slot; needs an empty cursor               |
| Q                                                 | Drops one item from the hovered slot                                              |
| Ctrl + Q                                          | Drops the hovered stack                                                           |
| Left click outside the window                     | Drops the cursor stack                                                            |
| Right click outside the window                    | Drops one item from the cursor stack                                              |
| Middle click (creative)                           | Puts a full stack copy of the item on the cursor                                  |
| Middle drag (creative)                            | Puts a full stack in each slot dragged across                                     |
| E or Escape                                       | Closes the screen                                                                 |

- Shift-click, number keys and drop keys follow the slot restrictions. For
  example, an item cannot be swapped into an output slot.
- Closing a screen while carrying a stack drops that stack.
- The mouse wheel has no effect on slots. Some screens use it to scroll a list.
- With the touchscreen mode option on, stacks are moved by pressing and
  dragging, and clicking outside with an empty cursor closes the screen.

## Tooltips, overlays, and hidden states

- Hovering a filled slot with an empty cursor shows the item tooltip: its name
  and any details the item adds. No item tooltip appears while the cursor
  carries a stack.
- During a drag, the cursor shows how many items will be left over. A yellow
  number on a slot means that slot reached its limit.
- A slot can be absent on some screens, such as the saddle slot on animals that
  cannot be saddled ([horse inventory](../containers/horse-inventory.md)).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ContainerScreen`, `Container`, `Slot`, `FurnaceFuelSlot`, `ShulkerBoxSlot`,
`PlayerContainer`, `EnchantmentContainer`, `BrewingStandContainer`,
`BeaconContainer`, `GameSettings` (default keys).
