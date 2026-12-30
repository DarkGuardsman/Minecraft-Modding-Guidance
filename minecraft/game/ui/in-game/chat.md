# Chat screen

The chat screen opens with `T`, or with `/` to start a command. Neither key
opens it when the Chat setting is "Hidden". The game keeps running while it is
open. For how messages look and fade when the screen is closed, see
[Chat overlay](../hud/chat-overlay.md).

![Chat screen](../images/chat.png)

## Parts

| Part            | Label             | Clickable states                                 | Leads to / effect                                                    |
| --------------- | ----------------- | ------------------------------------------------ | -------------------------------------------------------------------- |
| Input line      | None on screen    | Always focused; click to move the cursor         | A [text field](../components/text-field.md) for up to 256 characters |
| Message history | Past messages     | Text with a click action can be clicked          | See the table below                                                  |
| Scroll bar      | None              | Not clickable; shown when history does not fit   | Shows the scroll position                                            |
| Suggestion list | Completions       | Rows are clickable; shown when completions exist | Puts the completion in the input line                                |
| Usage hint      | Expected argument | Not clickable; shown for commands                | Shows the argument the command expects, or an error message          |

## Inputs

| Input                     | Effect                                                                 |
| ------------------------- | ---------------------------------------------------------------------- |
| `Enter` or keypad `Enter` | Sends the text (if not blank) and closes the screen                    |
| `Esc`                     | Closes the suggestion list if open; otherwise closes the screen        |
| `Up` / `Down`             | Moves through the suggestion list if open; otherwise through sent text |
| `Tab`                     | Completes a command or player name; repeat to cycle (`Shift` reverses) |
| `Page Up` / `Page Down`   | Scrolls the history by almost a full page                              |
| Mouse wheel               | Scrolls the suggestion list under the pointer, otherwise the history   |
| `Shift` + mouse wheel     | Scrolls the history one line at a time instead of seven                |
| Left click                | Selects a suggestion, or runs the click action of chat text            |

## Tooltips, overlays, and hidden elements

### Command suggestions and colors

- Up to 10 suggestions show at once. Dotted edges show that there are more above
  or below. The selected row is yellow.
- A suggestion can have a hover tooltip.
- With "Command Suggestions" on in
  [Chat Settings](../menus/chat-settings.md), the list opens as you type a
  command. With it off, press `Tab`.
- In a typed command, recognized arguments are colored, other command text is
  gray, and text the game cannot parse is red.

### Clickable and hoverable chat text

Hover and click work only while the chat screen is open. A message can carry:

| Action            | Effect                                                                                 |
| ----------------- | -------------------------------------------------------------------------------------- |
| Hover text        | Shows a [tooltip](../components/tooltip.md)                                            |
| Open a web link   | Opens it, after a [confirmation](../menus/confirmation-dialogs.md) if prompting is on  |
| Open a file       | Opens the file                                                                         |
| Suggest a command | Replaces the input line with the command                                               |
| Run a command     | Sends the command                                                                      |
| Insert text       | `Shift` + click types the text into the input line instead of running the click action |

Web links do nothing when the "Web Links" setting is off.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ChatScreen`, `NewChatGui`, `Screen`, `Minecraft`, `GameSettings`, and
`en_us.json`.
