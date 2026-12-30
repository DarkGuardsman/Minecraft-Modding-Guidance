# Chat overlay

Recent chat messages appear above the bottom left corner while you play. Open
the [chat screen](../in-game/chat.md) to type, scroll or click them.

![Chat overlay](../images/chat-overlay.png)

## Parts

| Part          | Label         | Clickable states                                         | Leads to / effect                                |
| ------------- | ------------- | -------------------------------------------------------- | ------------------------------------------------ |
| Message lines | Chat messages | Not clickable until the chat screen is open              | Each line shows for about 10 seconds, then fades |
| Background    | None          | Not clickable                                            | Shaded strip behind each line                    |
| Scroll bar    | None          | Not clickable; only on the chat screen with long history | Shows the scroll position                        |

Long messages wrap onto several lines. The history keeps up to 100 lines.

## Inputs

- `T` or `/`: opens the [chat screen](../in-game/chat.md).
- `F3` + `D`: clears the chat.
- `F1`: hides the HUD, including these lines.

## Tooltips, overlays, and hidden elements

- Hover text and click actions work only on the chat screen; see
  [clickable chat text](../in-game/chat.md#clickable-and-hoverable-chat-text).
- With the chat screen open, lines do not fade.
- [Chat Settings](../menus/chat-settings.md) control visibility, text opacity,
  background opacity, scale, width, and height when open and closed. With Chat
  set to "Hidden", no lines are drawn.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`NewChatGui`, `IngameGui`, `ChatOptionsScreen`, `KeyboardListener`, and
`en_us.json`.
