# Book and quill

This editor opens when you use a Book and Quill. It has two views: writing
pages, and signing the book. In a single-player world that is not open to LAN,
the game pauses while it is open.

![Book and quill editor](../images/book-and-quill.png)

## Parts

### Writing view

| Part           | Label               | Clickable states         | Leads to / effect                                                                   |
| -------------- | ------------------- | ------------------------ | ----------------------------------------------------------------------------------- |
| Page number    | Page (n) of (total) | Not clickable            | None                                                                                |
| Page text      | Your text           | Click and drag           | Places the cursor or selects text                                                   |
| Next arrow     | Arrow               | Always shown             | Next page; adds a new page at the end ([page button](../components/page-button.md)) |
| Previous arrow | Arrow               | Hidden on the first page | Previous page                                                                       |
| Button         | Sign                | Always                   | Opens the signing view                                                              |
| Button         | Done                | Always                   | Saves any changes and closes                                                        |

### Signing view

| Part        | Label                                                        | Clickable states              | Leads to / effect                       |
| ----------- | ------------------------------------------------------------ | ----------------------------- | --------------------------------------- |
| Heading     | Enter Book Title:                                            | Not clickable                 | None                                    |
| Title entry | Your title                                                   | Keyboard only                 | Up to 16 characters                     |
| Author      | by (your name)                                               | Not clickable                 | None                                    |
| Warning     | Note! When you sign the book, it will no longer be editable. | Not clickable                 | None                                    |
| Button      | Sign and Close                                               | Disabled while title is blank | Turns it into a written book and closes |
| Button      | Cancel                                                       | Always                        | Returns to the writing view             |

See [button](../components/button.md).

## Inputs

| Input                       | Effect                                                     |
| --------------------------- | ---------------------------------------------------------- |
| `Enter`                     | New line; in the signing view, signs if the title has text |
| `Backspace` / `Delete`      | Deletes text (only `Backspace` in the title)               |
| Arrow keys, `Home`, `End`   | Moves the cursor; `Shift` extends the selection            |
| `Ctrl` + `Left` / `Right`   | Moves by word                                              |
| `Ctrl` + `A`, `C`, `X`, `V` | Select all, copy, cut, paste                               |
| `Page Up` / `Page Down`     | Previous or next page                                      |
| Double click                | Selects a word; double click again selects the page        |
| `Esc`                       | Closes the editor **without saving** your changes          |

## Tooltips, overlays, and hidden elements

- A book holds up to 100 pages. Text that would overflow the visible page, or
  reach 1024 characters on a page, is not added.
- Empty pages at the end are removed when the book is saved.
- The arrows, "Sign" and "Done" are hidden in the signing view.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`EditBookScreen`, `ClientPlayerEntity`, `Screen`, and `en_us.json`.
