# Scrollable list

A list of rows between a header and a footer, used for worlds, servers,
languages, key bindings, resource packs, statistics, and option rows.

![A list with a selected row and a scroll bar](../images/scrollable-list.png)

## Parts

| Part       | Notes                                                       |
| ---------- | ----------------------------------------------------------- |
| Rows       | Equal height within one list; some rows hold their controls |
| Selection  | A box around the selected row, in lists that have selection |
| Scroll bar | 6 pixels wide, drawn only when the rows do not fit          |

## Inputs

| Input                    | Result                                           |
| ------------------------ | ------------------------------------------------ |
| Scroll wheel             | Scrolls half a row height per wheel step         |
| Left drag the scroll bar | Scrolls; dragging past an end jumps to that end  |
| Left click a row         | Selects it or clicks the control under pointer   |
| Up, down arrows          | Move the selection, scrolling to keep it visible |

- A row that is scrolled out of view cannot be clicked. Scroll first.
- Double click behavior and hover icons belong to the screen that owns the list.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`AbstractList`, `ExtendedList`, `AbstractOptionList`.
