# Grindstone

Removes enchantments and combines damaged items. Right click a grindstone to
open the screen, titled "Repair & Disenchant".

![The grindstone screen](../images/grindstone.png)

## Parts

| Part             | Name/label | Count and layout   | Accepts / clickable states                     | What it does or leads to       |
| ---------------- | ---------- | ------------------ | ---------------------------------------------- | ------------------------------ |
| Input slots      | No label   | 2, stacked         | Damageable or enchanted items, enchanted books | Items to process               |
| Result slot      | No label   | 1, right           | Output only                                    | Takes the result               |
| Cross over arrow | Red cross  | On the arrow       | Shown when inputs give no result               | Marks that nothing can be made |
| Player storage   | Inventory  | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md)    | Your items                     |

| Inputs                          | Result                                       |
| ------------------------------- | -------------------------------------------- |
| One enchanted item or book      | The same without enchantments; curses stay   |
| Two of the same damageable item | One repaired item with a 5% durability bonus |
| Two different items             | Nothing                                      |

A disenchanted book with no curses becomes a plain book.

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                           | Effect                                                     |
| ------------------------------- | ---------------------------------------------------------- |
| Take the result                 | Uses both inputs; removed enchantments can drop experience |
| Shift + click the result        | Moves it to your inventory                                 |
| Shift + click an input          | Moves it to your inventory                                 |
| Shift + click an inventory item | With a free input slot, moves a suitable item there        |
| Same, with both inputs filled   | Moves between the main rows and the hotbar                 |
| E or Escape                     | Closes the screen                                          |

While an input slot is free, Shift + click leaves unsuitable items where they
are. The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- Only item tooltips appear.
- Closing returns the inputs to your inventory, or drops what does not fit.
- The screen is usable only within 8 blocks of the grindstone.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`GrindstoneScreen`, `GrindstoneContainer`; English language file for the title.
