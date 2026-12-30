# Brewing stand

Brews potions using blaze powder as fuel. Right click a brewing stand to open
the screen, titled "Brewing Stand".

![The brewing stand screen](../images/brewing-stand.png)

## Parts

| Part            | Name/label | Count and layout   | Accepts / clickable states                  | What it does or leads to      |
| --------------- | ---------- | ------------------ | ------------------------------------------- | ----------------------------- |
| Bottle slots    | No label   | 3, bottom          | Potions and bottles that can brew, one each | The potions being made        |
| Ingredient slot | No label   | 1, top middle      | Brewing ingredients                         | Changes the potions           |
| Fuel slot       | No label   | 1, top left        | Blaze powder                                | Powers brewing                |
| Fuel bar        | No label   | Beside the fuel    | Not clickable                               | Fuel remaining                |
| Progress arrow  | Arrow      | Right of center    | Not clickable; shown while brewing          | Brewing progress              |
| Bubbles         | No label   | Left of center     | Not clickable; animated while brewing       | Shows that brewing is running |
| Player storage  | Inventory  | 27 main + 9 hotbar | Any item; see [Slot](../components/slot.md) | Your items                    |

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                         | Effect                                          |
| ----------------------------- | ----------------------------------------------- |
| Shift + click a stand slot    | Moves it to your inventory                      |
| Shift + click an ingredient   | Moves it to the ingredient slot                 |
| Shift + click a single bottle | Moves it to a free bottle slot                  |
| Shift + click blaze powder    | Goes only to the ingredient slot, never to fuel |
| Shift + click another item    | Moves between the main rows and the hotbar      |
| E or Escape                   | Closes the screen                               |

The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- Only item tooltips appear; the gauges have none.
- Items stay in the stand after you close the screen.
- A renamed stand shows its custom name as the title.
- Blaze powder is also an ingredient. To fuel the stand, place it in the fuel
  slot by clicking.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`BrewingStandScreen`, `BrewingStandContainer`, `PotionBrewing`; English
language file for the title.
