# Button

A rectangular button with a centered text label. It is the most common control
on menus.

![A normal, hovered, and disabled button](../images/button.png)

## States

| State          | Look                            | Reacts to input |
| -------------- | ------------------------------- | --------------- |
| Normal         | Gray button, light gray text    | Yes             |
| Hovered        | Highlighted button, yellow text | Yes             |
| Keyboard focus | Same look as hovered            | Yes             |
| Disabled       | Dark button, darker gray text   | No              |
| Hidden         | Not drawn                       | No              |

## Inputs

| Input                               | Result                             |
| ----------------------------------- | ---------------------------------- |
| Left click                          | Plays a click sound, runs action   |
| Right click, middle click           | Nothing                            |
| `Tab`, `Shift` + `Tab`              | Move focus to the next or previous |
| `Enter`, keypad `Enter`, or `Space` | Activates the focused button       |

## Tooltips and narration

- A button has no tooltip unless its screen draws one.
- With the narrator on, hovering an enabled button for 0.75 seconds reads its
  label followed by "button". A focused button is read after 0.2 seconds when
  the pointer enters it.

## Related

- [Cycle button](cycle-button.md)
- [Icon button](icon-button.md)
- [Components](README.md)

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`Widget`, `AbstractButton`, `Button`.
