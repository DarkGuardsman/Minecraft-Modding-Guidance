# Beacon

Chooses the status effect a beacon gives to nearby players. Right click a beacon
to open the screen.

![The beacon screen](../images/beacon.png)

## Parts

| Part              | Name/label        | Count and layout                 | Accepts / clickable states                        | What it does or leads to                |
| ----------------- | ----------------- | -------------------------------- | ------------------------------------------------- | --------------------------------------- |
| Primary buttons   | "Primary Power"   | 5, in rows of 2, 2 and 1         | Disabled, normal, hovered, selected               | Picks the main effect                   |
| Secondary buttons | "Secondary Power" | 1, or 2 once a primary is chosen | Disabled below pyramid level 4                    | Picks an extra effect or a stronger one |
| Payment slot      | No label          | 1                                | One emerald, diamond, gold ingot or iron ingot    | Price of the change                     |
| Payment icons     | No label          | 4 pictures                       | Not clickable                                     | Show the accepted items                 |
| Done button       | Check mark        | 1                                | Active with payment in place and a primary chosen | Applies the effects and closes          |
| Cancel button     | Cross             | 1                                | Always                                            | Closes without applying                 |
| Player storage    | Inventory         | 27 main + 9 hotbar               | Any item; see [Slot](../components/slot.md)       | Your items                              |

### Powers by pyramid level

| Pyramid level | Unlocks                                                    |
| ------------- | ---------------------------------------------------------- |
| 1             | Speed, Haste                                               |
| 2             | Resistance, Jump Boost                                     |
| 3             | Strength                                                   |
| 4             | Secondary: Regeneration, or level II of the chosen primary |

## Inputs

| Input                      | Effect                                               |
| -------------------------- | ---------------------------------------------------- |
| Left click a power button  | Selects it                                           |
| Left click Done            | Uses one payment item, applies the powers and closes |
| Left click Cancel          | Closes the screen                                    |
| Shift + click payment item | Moves one into the empty payment slot                |
| Shift + click the payment  | Moves it to your inventory                           |
| E or Escape                | Closes the screen                                    |

Other slot actions are in [Slot](../components/slot.md). The mouse wheel does
nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- A power button shows its effect name. A secondary level II choice adds "II".
- The Done and Cancel buttons show "Done" and "Cancel".
- A payment item left in the slot when the screen closes is dropped.
- A larger pyramid gives a longer range and duration.
- The screen is usable only within 8 blocks of the beacon.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`BeaconScreen`, `BeaconContainer`, `BeaconTileEntity`, `IForgeItem` (payment
items); English language file for labels.
