# Status bars

The status bars sit above the hotbar. Health, armor, food, air and experience
are shown in Survival and Adventure mode.

![Status bars](../images/status-bars.png)

## Parts

| Part           | Label                 | Clickable states                                                    | Leads to / effect                                |
| -------------- | --------------------- | ------------------------------------------------------------------- | ------------------------------------------------ |
| Health         | Hearts, left side     | Not clickable; Survival and Adventure                               | Each heart is two health points                  |
| Armor          | Icons above health    | Not clickable; shown only when you have armor points                | Each icon is two armor points                    |
| Food           | Icons, right side     | Not clickable; replaced by mount health while riding a living mount | Each icon is two food points                     |
| Air            | Bubbles above food    | Not clickable; while your eyes are underwater or air is refilling   | Remaining breath                                 |
| Mount health   | Hearts, right side    | Not clickable; while riding a living mount                          | Up to 30 hearts, in rows of 10                   |
| Experience bar | Bar with level number | Not clickable; Survival and Adventure                               | The number appears above level 0                 |
| Jump bar       | Charge bar            | Not clickable; while riding a mount that can jump                   | Replaces the experience bar; shows jump strength |

## Inputs

- `F1`: hides or shows the bars.
- No key or mouse action interacts with them.

## Tooltips, overlays, and hidden elements

- There are no tooltips.
- Hearts change appearance with Poison, Wither and in Hardcore worlds.
- Absorption adds extra hearts, and extra rows of hearts stack upward.
- Hearts flash after health changes, shake at 4 health points or less, and
  ripple with Regeneration.
- The Hunger effect changes the food icons. Food icons jitter when saturation is
  used up.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`IngameGui`, `PlayerController`, and `ClientPlayerEntity`.
