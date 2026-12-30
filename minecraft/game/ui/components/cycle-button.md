# Cycle button

A [button](button.md) whose label shows a setting and its current value, such as
`Graphics: Fancy`. Each activation moves to the next value.

![Buttons that show a setting and its value](../images/cycle-button.png)

## Behavior

| Input              | Result                                        |
| ------------------ | --------------------------------------------- |
| Left click         | Moves to the next value, wraps after the last |
| `Enter` or `Space` | Same, when the button has keyboard focus      |
| Right click        | Nothing; there is no step backwards           |

On and off switches on option screens are cycle buttons with the values `ON`
and `OFF`.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`OptionButton`, `AbstractButton`, `AbstractOption` and its subclasses.
