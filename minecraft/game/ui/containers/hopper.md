# Hopper

The five-slot screen of a hopper, titled "Item Hopper" by default. Right click a
hopper block or a Minecart with Hopper to open it.

![The hopper screen](../images/hopper.png)

## Parts

| Part           | Name/label    | Count and layout   | Accepts / clickable states                  | What it does or leads to |
| -------------- | ------------- | ------------------ | ------------------------------------------- | ------------------------ |
| Hopper slots   | "Item Hopper" | 5 in one row       | Any item                                    | Items the hopper holds   |
| Player storage | Inventory     | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items               |

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                           | Effect                            |
| ------------------------------- | --------------------------------- |
| Shift + click a hopper slot     | Moves the stack to your inventory |
| Shift + click an inventory slot | Moves the stack into the hopper   |
| E or Escape                     | Closes the screen                 |

The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- Only item tooltips appear; see [Slot](../components/slot.md).
- A renamed hopper shows its custom name as the title.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`HopperScreen`, `HopperContainer`, `HopperBlock`, `HopperMinecartEntity`;
English language file for titles.
