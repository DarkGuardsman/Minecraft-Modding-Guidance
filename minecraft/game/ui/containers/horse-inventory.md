# Horse inventory

The equipment and storage screen of horses, donkeys, mules, llamas and undead
horses. The animal must be tamed. Sneak and right click an adult, or press E
(the inventory key) while riding it. Right clicking with a saddle or armor also
opens it for some animals. The title is the animal's name.

![The horse inventory screen](../images/horse-inventory.png)

## Parts

| Part           | Name/label  | Count and layout                  | Accepts / clickable states                  | What it does or leads to |
| -------------- | ----------- | --------------------------------- | ------------------------------------------- | ------------------------ |
| Saddle slot    | Saddle icon | 1; only on animals that take one  | A saddle                                    | Saddles the animal       |
| Armor slot     | Armor icon  | 1; horses and llamas only         | Horse armor, or a carpet on a llama         | Armor or decoration      |
| Animal model   | No label    | 1                                 | Not clickable                               | Shows the animal         |
| Chest slots    | No label    | Donkey, mule: 15 (3 x 5)          | Any item; only with a chest fitted          | Animal storage           |
| Llama chest    | No label    | 3 to 15 (3 rows x 1 to 5 columns) | Any item; only with a chest fitted          | Animal storage           |
| Player storage | Inventory   | 27 main + 9 hotbar                | Any item; see [Slot](../components/slot.md) | Your items               |

Fit a chest by right clicking a tamed donkey, mule or llama with a chest item
while not sneaking.

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                           | Effect                                                            |
| ------------------------------- | ----------------------------------------------------------------- |
| Shift + click an animal slot    | Moves the stack to your inventory                                 |
| Shift + click an inventory item | Tries the armor slot, then the saddle slot, then the animal chest |
| E or Escape                     | Closes the screen                                                 |

The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- Saddle, armor and chest areas are absent when the animal cannot use them.
- The animal model turns toward the pointer.
- The screen is usable only within 8 blocks of the living animal.
- A llama's chest has as many columns as the llama's strength, from 1 to 5.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`HorseInventoryScreen`, `HorseInventoryContainer`, `AbstractHorseEntity`,
`AbstractChestedHorseEntity`, `HorseEntity`, `LlamaEntity`,
`SkeletonHorseEntity`, `ZombieHorseEntity`, `Minecraft`.
