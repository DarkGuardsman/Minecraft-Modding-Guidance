# Villager trading

Buys and sells items with a villager or wandering trader. Right click one that
has trades. Babies, sleeping villagers, merchants already trading and merchants
without offers do not open it. A villager also does not open it while you sneak.

![The villager trading screen](../images/villager-trading.png)

## Parts

| Part           | Name/label             | Count and layout           | Accepts / clickable states                  | What it does or leads to          |
| -------------- | ---------------------- | -------------------------- | ------------------------------------------- | --------------------------------- |
| Trade list     | "Trades"               | Up to 7 visible rows, left | Each row clickable                          | Selects a trade and fills payment |
| Trade row      | Cost, arrow, result    | 1 or 2 costs and 1 result  | Arrow is crossed when out of stock          | Shows one offer                   |
| Scroll bar     | No label               | Beside the list            | Active with more than 7 trades              | Scrolls the list                  |
| Title          | Name and level         | Top                        | Not clickable                               | "Novice" to "Master"              |
| Experience bar | No label               | Under the title            | Not clickable                               | Progress to the next level        |
| Payment slots  | No label               | 2                          | Any item                                    | What you pay                      |
| Result slot    | No label               | 1                          | Output only                                 | Take the goods                    |
| Large cross    | Red cross on the arrow | Between payment and result | Shown when the selected trade is sold out   | Marks the trade as unavailable    |
| Player storage | Inventory              | 27 main + 9 hotbar         | Any item; see [Slot](../components/slot.md) | Your items                        |

The level names are "Novice", "Apprentice", "Journeyman", "Expert" and "Master".
The level and experience bar appear only for merchants that level up.

## Inputs

See [Slot](../components/slot.md) for clicks, drags and number keys.

| Input                              | Effect                                                 |
| ---------------------------------- | ------------------------------------------------------ |
| Click a trade row                  | Selects it and moves matching items into payment slots |
| Mouse wheel or dragging scroll bar | Scrolls the trade list                                 |
| Shift + click the result           | Trades repeatedly while the payment and room allow     |
| Shift + click a payment slot       | Moves it to your inventory                             |
| Shift + click an inventory slot    | Moves between the main rows and the hotbar             |
| Double left click                  | Does not collect matching stacks on this screen        |
| E or Escape                        | Closes the screen                                      |

There is no text field.

## Tooltips, overlays, and hidden states

- Hovering an item in a trade row shows its item tooltip.
- A changed price shows the original number crossed out beside the new one.
- Hovering the large cross can show "Villagers restock up to two times per day."
- Closing returns payment items to your inventory, or drops what does not fit.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`MerchantScreen`, `MerchantContainer`, `MerchantResultSlot`, `VillagerEntity`,
`WanderingTraderEntity`; English language file for labels.
