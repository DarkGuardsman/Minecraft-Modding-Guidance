# Dispenser and dropper

Both blocks use the same 3 x 3 storage screen. Right click the block to open it.
The title reads "Dispenser" or "Dropper".

![The dispenser screen](../images/dispenser-and-dropper.png)

## Parts

| Part           | Name/label             | Count and layout   | Accepts / clickable states                  | What it does or leads to                         |
| -------------- | ---------------------- | ------------------ | ------------------------------------------- | ------------------------------------------------ |
| Block slots    | "Dispenser", "Dropper" | 9 (3 x 3)          | Any item                                    | Items the block releases when redstone powers it |
| Player storage | Inventory              | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items                                       |

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                           | Effect                            |
| ------------------------------- | --------------------------------- |
| Shift + click a block slot      | Moves the stack to your inventory |
| Shift + click an inventory slot | Moves the stack into the block    |
| E or Escape                     | Closes the screen                 |

The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- Only item tooltips appear; see [Slot](../components/slot.md).
- There are no buttons or gauges. The screen does not trigger the block.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`DispenserScreen`, `DispenserContainer`, `DispenserBlock`, `DropperBlock`,
`DispenserTileEntity`; English language file for titles.
