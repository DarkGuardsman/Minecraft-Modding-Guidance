# Anvil

Repairs, combines and renames items for experience levels. Right click an anvil
to open the screen, titled "Repair & Name".

![The anvil screen](../images/anvil.png)

## Parts

| Part             | Name/label            | Count and layout   | Accepts / clickable states                    | What it does or leads to              |
| ---------------- | --------------------- | ------------------ | --------------------------------------------- | ------------------------------------- |
| Name field       | Item name             | 1, top             | Editable only with an item in the first input | Renames the result; 35 characters     |
| First input      | No label              | 1, left            | Any item                                      | Item to repair, enchant or rename     |
| Second input     | No label              | 1, middle          | Any item                                      | Repair material, second item, or book |
| Result slot      | No label              | 1, right           | Output only; takeable with enough levels      | Takes the result and charges levels   |
| Cross over arrow | Red cross             | On the arrow       | Shown when inputs give no result              | Marks an impossible combination       |
| Cost text        | "Enchantment Cost: N" | Below the slots    | Green, or red                                 | Level price                           |
| Player storage   | Inventory             | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md)   | Your items                            |

## Inputs

See [Slot](../components/slot.md) for clicks, drags and double clicks.

| Input                           | Effect                                            |
| ------------------------------- | ------------------------------------------------- |
| Shift + click the result        | Takes it into your inventory if you can pay       |
| Shift + click an input          | Moves the stack to your inventory                 |
| Shift + click an inventory item | Moves it to a free or matching input slot         |
| Typing                          | Edits the name while the field is active          |
| Escape                          | Closes the screen                                 |
| E                               | Typed into an active name field; otherwise closes |

While the name field is active, keys such as the number keys and Q go to the
field and do not move or drop items. The mouse wheel does nothing.

## Tooltips, overlays, and hidden states

- Cost text is red when you lack the levels.
- Outside creative mode, a cost of 40 or more shows "Too Expensive!" and gives
  no result. A rename alone is capped at 39.
- Taking a result outside creative mode can damage the anvil.
- Closing returns the inputs to your inventory, or drops what does not fit.
- The screen is usable only within 8 blocks of the anvil.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`AnvilScreen`, `RepairContainer`; English language file for labels.
