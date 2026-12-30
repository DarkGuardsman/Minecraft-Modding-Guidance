# Slider

A button-shaped track with a draggable handle that sets a value in a range. The
label shows the setting and value.

![Sliders with their handles](../images/slider.png)

## Inputs

| Input                     | Result                                         |
| ------------------------- | ---------------------------------------------- |
| Left click on the track   | Moves the handle to the pointer                |
| Left drag                 | Moves the handle with the pointer              |
| Release                   | Plays the click sound                          |
| Left or right arrow       | With focus, moves the handle by one pixel step |
| `Tab`, `Shift` + `Tab`    | Move focus                                     |
| Right click, scroll wheel | Nothing                                        |

- The value changes while dragging, not only on release.
- Settings with fixed steps snap to the nearest step, so one arrow press may not
  visibly change the value. Unverified: which settings this affects in practice.

## Narration

With the narrator on, a hovered slider is read as its label followed by
"slider".

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`AbstractSlider`, `OptionSlider`.
