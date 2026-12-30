# Written book and lectern

The book reader opens when you read a written book, or a book placed on a
lectern. To write a book, see [Book and quill](book-and-quill.md).

![Written book reader](../images/written-book-and-lectern.png)

## Parts

| Part           | Label               | Clickable states                                     | Leads to / effect                                       |
| -------------- | ------------------- | ---------------------------------------------------- | ------------------------------------------------------- |
| Page number    | Page (n) of (total) | Not clickable                                        | None                                                    |
| Page text      | Book text           | Only text with a click action                        | See below                                               |
| Next arrow     | Arrow               | Hidden on the last page                              | Next page ([page button](../components/page-button.md)) |
| Previous arrow | Arrow               | Hidden on the first page                             | Previous page                                           |
| Button         | Done                | Always                                               | Closes the reader                                       |
| Button         | Take Book           | Lectern only, when you are allowed to edit the world | Takes the book from the lectern                         |

See [button](../components/button.md).

## Inputs

- `Page Up` / `Page Down`: previous or next page.
- Left click: arrows, buttons and clickable text.
- `Esc`: closes the reader.

## Tooltips, overlays, and hidden elements

- Text with hover content shows a [tooltip](../components/tooltip.md).
- Clickable text can turn to another page, run a command (which also closes the
  reader), or act like [clickable chat text](chat.md#clickable-and-hoverable-chat-text),
  for example by opening a web link.
- A written book with invalid data shows `* Invalid book tag *` in dark red.
- Reading a written book pauses a single-player world that is not open to LAN.
  Reading at a lectern does not pause.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ReadBookScreen`, `LecternScreen`, `ClientPlayNetHandler`, `Screen`, and
`en_us.json`.
