# Mouse settings

Mouse behavior options. Press `Mouse Settings...` on [Controls](controls.md).

![Mouse settings screen](../images/mouse-settings.png)

## Parts

| Label                | Type                                          | Values                                        | Effect                                      |
| -------------------- | --------------------------------------------- | --------------------------------------------- | ------------------------------------------- |
| `Sensitivity`        | [slider](../components/slider.md)             | `*yawn*` (0), up to 199%, `HYPERSPEED!!!`     | Look speed                                  |
| `Invert Mouse`       | [cycle button](../components/cycle-button.md) | ON, OFF                                       | Reverses vertical look                      |
| `Scroll Sensitivity` | slider                                        | 0.01 to 10.00                                 | Scroll wheel speed                          |
| `Discrete Scrolling` | cycle button                                  | ON, OFF                                       | Counts each scroll as one step              |
| `Touchscreen Mode`   | cycle button                                  | ON, OFF                                       | Touch-friendly behavior                     |
| `Raw input`          | cycle button                                  | ON, OFF; shown only if the system supports it | Reads the mouse without system acceleration |
| `Done`               | [button](../components/button.md)             | Enabled                                       | [Controls](controls.md)                     |

## Inputs

- Click a cycle button. Click or drag a slider; Left and Right adjust a focused
  slider.
- Escape saves and closes to the title screen or the game, not to Controls.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- With Touchscreen Mode on, the hover arrows in the world, server, and resource
  pack lists are always shown.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`MouseSettingsScreen`, `AbstractOption`, `SliderMultiplierOption`, and
`en_us.json`.
