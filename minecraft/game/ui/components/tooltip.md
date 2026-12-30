# Tooltip

A dark box with a purple border that appears next to the pointer and describes
what it is over. A tooltip cannot be clicked.

![An item tooltip in an inventory](../images/tooltip.png)

## Where tooltips appear

| Over                                  | Content                             |
| ------------------------------------- | ----------------------------------- |
| An item in a [slot](slot.md)          | Name, then details such as enchants |
| A [recipe book](recipe-book.md) entry | The result item and craft hints     |
| Creative inventory tabs               | Tab name                            |
| Advancement icons                     | Title and description box           |
| Chat or book text with hover data     | Text, an item, or an entity         |
| Some option buttons and list icons    | An explanation                      |

## Behavior

- Item tooltips are hidden while the pointer holds an item stack.
- `F3` + `H` turns advanced tooltips on and off. Advanced tooltips add the item
  identifier and durability.
- Entity hover text in chat appears only with advanced tooltips on.
- The box moves to stay inside the window.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`Screen`, `ContainerScreen`, `KeyboardListener`, `ItemStack` tooltip calls.
