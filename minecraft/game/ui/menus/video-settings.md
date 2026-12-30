# Video settings

Graphics and display options in a scrolling list. Press `Video Settings...` on
[Options](options.md).

![Video settings screen](../images/video-settings.png)

## Parts

Each entry is a [slider](../components/slider.md) or a
[cycle button](../components/cycle-button.md) in a
[scrolling list](../components/scrollable-list.md). All are enabled.

| Label                   | Type   | Values                                                                                   |
| ----------------------- | ------ | ---------------------------------------------------------------------------------------- |
| `Fullscreen Resolution` | slider | `Current` or a monitor mode; reads `Setting unavailable` without a monitor               |
| `Graphics`              | cycle  | `Fancy`, `Fast`                                                                          |
| `Render Distance`       | slider | 2 to 32 chunks with 64-bit Java and about 1 GB or more of game memory, otherwise 2 to 16 |
| `Smooth Lighting`       | cycle  | `OFF`, `Minimum`, `Maximum`                                                              |
| `Max Framerate`         | slider | 10 to 250 fps in steps of 10, then `Unlimited`                                           |
| `Use VSync`             | cycle  | ON, OFF                                                                                  |
| `View Bobbing`          | cycle  | ON, OFF                                                                                  |
| `GUI Scale`             | cycle  | `Auto`, then 1 up to what the window allows                                              |
| `Attack Indicator`      | cycle  | `OFF`, `Crosshair`, `Hotbar`                                                             |
| `Brightness`            | slider | `Moody` (0), `+1%` to `+99%`, `Bright`                                                   |
| `Clouds`                | cycle  | `OFF`, `Fast`, `Fancy`                                                                   |
| `Fullscreen`            | cycle  | ON, OFF                                                                                  |
| `Particles`             | cycle  | `All`, `Decreased`, `Minimal`                                                            |
| `Mipmap Levels`         | slider | `OFF`, 1 to 4                                                                            |
| `Entity Shadows`        | cycle  | ON, OFF                                                                                  |
| `Biome Blend`           | slider | `OFF`, then 3x3 up to 15x15                                                              |

`Done` below the list saves and returns to [Options](options.md).

## Inputs

- Scroll with the mouse wheel or drag the scrollbar.
- Click a cycle button to step forward. Click or drag a slider; Left and Right
  adjust a focused slider.
- Escape saves and closes to the title screen or the game, not to Options.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- A new `GUI Scale` applies when you click it. A new fullscreen resolution is
  applied with `Done`.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`VideoSettingsScreen`, `AbstractOption`, `FullscreenResolutionOption`,
`GameSettings`, and `en_us.json`.
