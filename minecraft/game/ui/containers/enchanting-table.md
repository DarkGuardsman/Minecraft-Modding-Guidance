# Enchanting table

Adds random enchantments to an item for experience levels and lapis lazuli.
Right click an enchanting table to open the screen, titled "Enchant".

![The enchanting table screen](../images/enchanting-table.png)

## Parts

| Part           | Name/label         | Count and layout   | Accepts / clickable states                  | What it does or leads to       |
| -------------- | ------------------ | ------------------ | ------------------------------------------- | ------------------------------ |
| Item slot      | No label           | 1                  | Any item, one only                          | The item to enchant            |
| Lapis slot     | No label           | 1                  | Lapis lazuli                                | Payment                        |
| Offer buttons  | Runes and a number | 3 stacked          | Empty, dimmed, or clickable                 | Applies that enchantment offer |
| Book picture   | No label           | 1, animated        | Not clickable                               | Opens when offers exist        |
| Player storage | Inventory          | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items                     |

The number on a button is the level you need. The first, second and third button
cost 1, 2 and 3 lapis lazuli and 1, 2 and 3 levels.

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                           | Effect                                                     |
| ------------------------------- | ---------------------------------------------------------- |
| Click an offer button           | Enchants the item; no lapis or levels are used in creative |
| Shift + click the item or lapis | Moves it to your inventory                                 |
| Shift + click lapis lazuli      | Moves it to the lapis slot                                 |
| Shift + click another item      | Moves one into the item slot if that slot is empty         |
| E or Escape                     | Closes the screen                                          |

The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- The rune text is decorative and does not name the enchantment.
- Hovering an offer shows one enchantment as "(name) . . . ?".
- Outside creative it also shows "1 Lapis Lazuli" or "N Lapis Lazuli" (red when
  you have too few) and "1 Enchantment Level" or "N Enchantment Levels", or
  "Level requirement: N" in red when your level is too low.
- A hovered clickable button is highlighted and its text changes color.
- No offers appear for items that cannot be enchanted. Nearby bookshelves raise
  the offered levels.
- Closing returns both slots to your inventory, or drops what does not fit.
- The screen is usable only within 8 blocks of the table.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`EnchantmentScreen`, `EnchantmentContainer`; English language file for tooltips.
