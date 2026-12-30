# Accessibility features

Settings and behaviors that change how the interface can be seen, heard, or
operated. The [accessibility settings](menus/accessibility-settings.md) screen
collects the main options.

## Narrator

| Fact     | Detail                                                       |
| -------- | ------------------------------------------------------------ |
| Values   | OFF, Narrates all, Narrates chat, Narrates system            |
| Shortcut | `Ctrl` + `B` cycles the value, unless a text field has focus |
| Notice   | A [toast](components/toast.md) reports the new value         |
| Missing  | Shows "Not available" and the option button is disabled      |

Interface narration (buttons, sliders, text fields) is read in "all" and
"system" modes, not in "chat" mode or when off.

## Keyboard use

| Input                  | Result                                       |
| ---------------------- | -------------------------------------------- |
| `Tab`, `Shift` + `Tab` | Move focus forward or backward on a screen   |
| `Enter` or `Space`     | Activate the focused button                  |
| Left, right arrows     | Adjust the focused slider                    |
| Up, down arrows        | Move through a list                          |
| `Escape`               | Close the screen, where the screen allows it |

Item slots are not part of `Tab` focus. A focused button or slider looks like a
hovered one.

## Other options

| Option                  | Effect                                               |
| ----------------------- | ---------------------------------------------------- |
| Show Subtitles          | Lists nearby sounds as [subtitles](hud/subtitles.md) |
| Text Background         | Background behind chat only or all text              |
| Text Background Opacity | How dark that background is                          |
| Chat Text Opacity       | Fades chat text                                      |
| Auto-Jump               | Jumps up one-block steps while walking               |

Controls also offers hold or toggle modes for sneak and sprint. See
[controls](menus/controls.md).

## Sources

[Minecraft 1.14.4 client source](../../../references/minecraft-client-source-1.14.4.md):
`AccessibilityScreen`, `NarratorChatListener`, `KeyboardListener`, `Widget`,
`Screen`.
