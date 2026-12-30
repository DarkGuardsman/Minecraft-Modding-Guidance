# Stonecutter

Cuts one block into a chosen shape. Right click a stonecutter to open the
screen, titled "Stonecutter".

![The stonecutter screen](../images/stonecutter.png)

## Parts

| Part           | Name/label   | Count and layout            | Accepts / clickable states                  | What it does or leads to |
| -------------- | ------------ | --------------------------- | ------------------------------------------- | ------------------------ |
| Input slot     | No label     | 1, left                     | Any item                                    | The material             |
| Recipe buttons | Result icons | 12 visible, 4 wide x 3 rows | Normal, hovered, selected                   | Picks what to make       |
| Scroll bar     | No label     | Right of the buttons        | Active with more than 12 recipes            | Scrolls the recipes      |
| Result slot    | No label     | 1, right                    | Output only                                 | Takes the product        |
| Player storage | Inventory    | 27 main + 9 hotbar          | Any item; see [Slot](../components/slot.md) | Your items               |

## Inputs

See [Slot](../components/slot.md) for clicks, drags, number keys and drop keys.

| Input                              | Effect                                          |
| ---------------------------------- | ----------------------------------------------- |
| Click a recipe button              | Shows its product in the result slot            |
| Mouse wheel or dragging scroll bar | Scrolls the recipes                             |
| Take the result                    | Uses one input item                             |
| Shift + click the result           | Cuts repeatedly while input and room last       |
| Shift + click the input            | Moves it to your inventory                      |
| Shift + click a cuttable item      | Moves it to the input slot                      |
| Shift + click another item         | Moves between the main rows and the hotbar      |
| Double left click                  | Does not collect matching stacks on this screen |
| E or Escape                        | Closes the screen                               |

There is no text field.

## Tooltips, overlays, and hidden states

- Recipe buttons appear only when the input item has stonecutting recipes. They
  have no tooltips.
- Changing to a different input item clears the selection.
- Closing returns the input to your inventory, or drops it if it does not fit.
- The screen is usable only within 8 blocks of the stonecutter.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`StonecutterScreen`, `StonecutterContainer`; English language file for the
title.
