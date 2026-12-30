# Chat settings

Chat appearance and behavior. Press `Chat Settings...` on
[Options](options.md).

![Chat settings screen](../images/chat-settings.png)

## Parts

[Cycle buttons](../components/cycle-button.md) and
[sliders](../components/slider.md). All are enabled unless noted.

| Label                     | Type                              | Values                                                                                   |
| ------------------------- | --------------------------------- | ---------------------------------------------------------------------------------------- |
| `Chat`                    | cycle                             | `Shown`, `Commands Only`, `Hidden`                                                       |
| `Colors`                  | cycle                             | ON, OFF                                                                                  |
| `Web Links`               | cycle                             | ON, OFF: whether chat links can be clicked                                               |
| `Prompt on Links`         | cycle                             | ON, OFF: ask before opening a link                                                       |
| `Chat Text Opacity`       | slider                            | 10% to 100%                                                                              |
| `Text Background Opacity` | slider                            | 0% to 100%                                                                               |
| `Scale`                   | slider                            | `OFF`, then up to 100%                                                                   |
| `Width`                   | slider                            | 40 px to 320 px                                                                          |
| `Focused Height`          | slider                            | 20 px to 180 px                                                                          |
| `Unfocused Height`        | slider                            | 20 px to 180 px                                                                          |
| `Reduced Debug Info`      | cycle                             | ON, OFF                                                                                  |
| `Command Suggestions`     | cycle                             | ON, OFF                                                                                  |
| `Narrator`                | cycle                             | `OFF`, `Narrates all`, `Narrates chat`, `Narrates system`; disabled with `Not available` |
| `Done`                    | [button](../components/button.md) | Returns to [Options](options.md)                                                         |

## Inputs

- Click a cycle button. Click or drag a slider; Left and Right adjust a focused
  slider.
- Ctrl+B changes the narrator mode.
- Escape saves and closes to the title screen or the game, not to Options.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- Link prompts are described in
  [confirmation dialogs](confirmation-dialogs.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ChatOptionsScreen`, `AbstractOption`, `NewChatGui`, `KeyboardListener`, and
`en_us.json`.
