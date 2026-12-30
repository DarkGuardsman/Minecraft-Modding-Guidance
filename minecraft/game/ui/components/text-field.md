# Text field

A single-line box for typed text, such as a world name or a server address.

![A focused text field with text and cursor](../images/text-field.png)

## States

| State      | Look                                  | Accepts typing |
| ---------- | ------------------------------------- | -------------- |
| Focused    | Blinking cursor                       | Yes            |
| Unfocused  | No cursor                             | No             |
| Read-only  | Darker text                           | No             |
| Suggestion | Gray completion text after the cursor | Not applicable |
| Hidden     | Not drawn                             | No             |

A field has a maximum length (32 characters unless its screen sets another).
Some fields reject characters that do not fit, such as letters in a number box.

## Inputs

| Input                       | Result                                    |
| --------------------------- | ----------------------------------------- |
| Left click inside           | Focuses and places the cursor             |
| Left click outside          | Removes focus, unless the screen locks it |
| Typing                      | Inserts at the cursor or over a selection |
| `Backspace`, `Delete`       | Delete before or after the cursor         |
| Left, right arrows          | Move the cursor                           |
| `Home`, `End`               | Jump to the start or end                  |
| `Shift` + movement          | Extend the selection                      |
| `Ctrl` + `A`, `C`, `V`, `X` | Select all, copy, paste, cut              |
| `Ctrl` + arrows             | Move by word                              |
| `Ctrl` + `Backspace`        | Delete by word                            |

macOS uses the `Command` key in place of `Ctrl`.

## Narration

With the narrator on, the field is read as its name and content.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`TextFieldWidget`, `Screen`.
