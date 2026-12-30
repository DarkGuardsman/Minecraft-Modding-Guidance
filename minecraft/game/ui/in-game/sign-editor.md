# Sign editor

The sign editor opens when the game asks you to write on a sign. It shows a
large preview of the sign with four lines.

![Sign editor](../images/sign-editor.png)

## Parts

| Part         | Label             | Clickable states | Leads to / effect                    |
| ------------ | ----------------- | ---------------- | ------------------------------------ |
| Title        | Edit sign message | Not clickable    | None                                 |
| Sign preview | Your text         | Not clickable    | Shows the four lines and the cursor  |
| Button       | Done              | Always           | Saves the text and closes the editor |

See [button](../components/button.md).

## Inputs

| Input                       | Effect                                          |
| --------------------------- | ----------------------------------------------- |
| Typing                      | Adds text to the current line                   |
| `Up`                        | Previous line; wraps from the first to the last |
| `Down` or `Enter`           | Next line; wraps from the last to the first     |
| `Left` / `Right`            | Moves the cursor                                |
| `Backspace` / `Delete`      | Deletes text                                    |
| `Ctrl` + `A`, `C`, `X`, `V` | Select all, copy, cut, paste                    |
| `Esc`                       | Saves the text and closes the editor            |

Each line is limited by its drawn width, not by a character count.

## Tooltips, overlays, and hidden elements

- The text is sent whenever the editor closes, so there is no cancel option.
- The editor closes by itself if the sign block is no longer there.
- In a single-player world that is not open to LAN, the game pauses while the
  editor is open.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`EditSignScreen`, `TextInputUtil`, `ClientPlayNetHandler`, `Screen`, and
`en_us.json`.
