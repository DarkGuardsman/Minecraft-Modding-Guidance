# Accessibility settings

Narrator, subtitle, and readability options. Press the person button on the
[main menu](main-menu.md) or `Accessibility Settings...` on
[Options](options.md). See also the [accessibility guide](../accessibility.md).

![Accessibility settings screen](../images/accessibility-settings.png)

## Parts

| Label                     | Type                                          | Values                                                                                   | Effect                        |
| ------------------------- | --------------------------------------------- | ---------------------------------------------------------------------------------------- | ----------------------------- |
| `Narrator`                | [cycle button](../components/cycle-button.md) | `OFF`, `Narrates all`, `Narrates chat`, `Narrates system`; disabled with `Not available` | Reads text aloud              |
| `Show Subtitles`          | cycle button                                  | ON, OFF                                                                                  | Captions for sounds           |
| `Text Background Opacity` | [slider](../components/slider.md)             | 0% to 100%                                                                               | Darkness behind text          |
| `Text Background`         | cycle button                                  | `Chat`, `Everywhere`                                                                     | Where the background is drawn |
| `Chat Text Opacity`       | slider                                        | 10% to 100%                                                                              | Chat text visibility          |
| `Auto-Jump`               | cycle button                                  | ON, OFF                                                                                  | Jump up blocks automatically  |
| `Done`                    | [button](../components/button.md)             | Enabled                                                                                  | Previous screen               |

## Inputs

- Click a cycle button. Click or drag a slider; Left and Right adjust a focused
  slider.
- Ctrl+B changes the narrator mode on this and other screens, except while
  typing in a text field.
- Escape saves and closes to the title screen or the game.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`AccessibilityScreen`, `AbstractOption`, `KeyboardListener`, and `en_us.json`.
