# Shulker box

The storage screen of a shulker box, a container that keeps its items when
broken and carried. Right click a placed shulker box to open it.

![The shulker box screen](../images/shulker-box.png)

## Parts

| Part           | Name/label    | Count and layout   | Accepts / clickable states                  | What it does or leads to |
| -------------- | ------------- | ------------------ | ------------------------------------------- | ------------------------ |
| Box slots      | "Shulker Box" | 27 (3 x 9)         | Any item except shulker boxes               | Stores items             |
| Player storage | Inventory     | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items               |

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                           | Effect                                             |
| ------------------------------- | -------------------------------------------------- |
| Shift + click a box slot        | Moves the stack to your inventory                  |
| Shift + click an inventory slot | Moves the stack into the box, except shulker boxes |
| E or Escape                     | Closes the screen                                  |

The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- A closed box opens only if there is room for the lid in the direction it
  faces.
- Hovering a shulker box item lists up to five of its stacks, then
  "and (number) more..." for the rest.
- A renamed box shows its custom name as the title.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ShulkerBoxScreen`, `ShulkerBoxContainer`, `ShulkerBoxSlot`, `ShulkerBoxBlock`;
English language file.
