# Loom

Adds patterns to banners. Right click a loom to open the screen, titled "Loom".

![The loom screen](../images/loom.png)

## Parts

| Part           | Name/label       | Count and layout    | Accepts / clickable states                  | What it does or leads to |
| -------------- | ---------------- | ------------------- | ------------------------------------------- | ------------------------ |
| Banner slot    | Banner outline   | 1                   | Banners                                     | The banner to decorate   |
| Dye slot       | Dye outline      | 1                   | Dyes                                        | Color of the new pattern |
| Pattern slot   | Pattern outline  | 1                   | Banner pattern items                        | Gives a special pattern  |
| Pattern list   | Pattern pictures | 4 x 4 visible       | Normal, hovered, selected                   | Picks the pattern        |
| Scroll bar     | No label         | Right of the list   | Active when the list is shown               | Scrolls the list         |
| Preview        | No label         | Large banner, right | Not clickable                               | Shows the result         |
| Result slot    | No label         | 1                   | Output only                                 | Takes the banner         |
| Player storage | Inventory        | 27 main + 9 hotbar  | Any item; see [Slot](../components/slot.md) | Your items               |

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                              | Effect                                              |
| ---------------------------------- | --------------------------------------------------- |
| Click a pattern                    | Selects it and plays a sound                        |
| Mouse wheel or dragging scroll bar | Scrolls the pattern list                            |
| Take the result                    | Uses one banner and one dye; the pattern item stays |
| Shift + click a banner             | Moves it to the banner slot                         |
| Shift + click a dye                | Moves it to the dye slot                            |
| Shift + click a pattern item       | Moves it to the pattern slot                        |
| Shift + click the result or inputs | Moves it to your inventory                          |
| Shift + click another item         | Moves between the main rows and the hotbar          |
| E or Escape                        | Closes the screen                                   |

There is no text field.

## Tooltips, overlays, and hidden states

- The list appears when a banner and dye are in place without a pattern item.
  With a pattern item, only that pattern is shown.
- A banner that already has six patterns offers no more, and a warning mark
  appears on the result slot.
- The pattern pictures have no tooltips.
- Closing returns the inputs to your inventory, or drops what does not fit.
- The screen is usable only within 8 blocks of the loom.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`LoomScreen`, `LoomContainer`; English language file for the title.
