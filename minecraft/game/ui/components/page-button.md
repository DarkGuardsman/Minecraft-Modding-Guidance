# Page button

An arrow that turns one page of a book.

![Book page arrows](../images/page-button.png)

## States

| State   | Look                                     |
| ------- | ---------------------------------------- |
| Normal  | Arrow pointing forward or back           |
| Hovered | Highlighted arrow                        |
| Hidden  | Not drawn when there is no page that way |

## Inputs

Left click turns the page. It plays a page-turn sound on the
[written book and lectern](../in-game/written-book-and-lectern.md). `Page Up`
and `Page Down` also turn pages on book screens.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ChangePageButton`, `ReadBookScreen`, `EditBookScreen`.
