# Skin customization

Shows or hides the outer layers of your skin and sets your main hand. Press
`Skin Customization...` on [Options](options.md).

![Skin customization screen](../images/skin-customization.png)

## Parts

| Label             | Type                                          | Values          | Effect                          |
| ----------------- | --------------------------------------------- | --------------- | ------------------------------- |
| `Cape`            | [cycle button](../components/cycle-button.md) | ON, OFF         | Cape                            |
| `Jacket`          | cycle button                                  | ON, OFF         | Torso layer                     |
| `Left Sleeve`     | cycle button                                  | ON, OFF         | Left arm layer                  |
| `Right Sleeve`    | cycle button                                  | ON, OFF         | Right arm layer                 |
| `Left Pants Leg`  | cycle button                                  | ON, OFF         | Left leg layer                  |
| `Right Pants Leg` | cycle button                                  | ON, OFF         | Right leg layer                 |
| `Hat`             | cycle button                                  | ON, OFF         | Head layer                      |
| `Main Hand`       | cycle button                                  | `Left`, `Right` | Which hand holds your main item |
| `Done`            | [button](../components/button.md)             | Enabled         | [Options](options.md)           |

## Inputs

- Click a button to change it. Tab moves the focus; Enter or Space presses it.
- Escape saves and closes to the title screen or the game, not to Options.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. The screen has no preview of your character.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`CustomizeSkinScreen`, `PlayerModelPart`, and `en_us.json`.
