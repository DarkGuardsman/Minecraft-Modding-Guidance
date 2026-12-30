# Chest

The storage screen for chests and chest-like containers. Right click the block,
or the minecart, to open it.

![A chest screen](../images/chest.png)

## Variants and sizes

| Container           | Title                 | Storage slots    | Notes                                              |
| ------------------- | --------------------- | ---------------- | -------------------------------------------------- |
| Chest               | "Chest"               | 27 (3 x 9)       | Does not open under a solid block or a sitting cat |
| Large chest         | "Large Chest"         | 54 (6 x 9)       | Two joined chests; blocked if either half is       |
| Trapped chest       | "Chest"               | 27, or 54 joined | Follows the chest rules                            |
| Barrel              | "Barrel"              | 27 (3 x 9)       | Opens even with a block above                      |
| Ender chest         | "Ender Chest"         | 27 (3 x 9)       | Personal storage; not opened under a solid block   |
| Minecart with Chest | "Minecart with Chest" | 27 (3 x 9)       | A chest on a minecart                              |

An ender chest shows your own ender storage, whichever ender chest you open.

## Parts

| Part            | Name/label  | Count and layout    | Accepts / clickable states                  | What it does or leads to |
| --------------- | ----------- | ------------------- | ------------------------------------------- | ------------------------ |
| Container slots | Title above | 27 or 54, rows of 9 | Any item; see [Slot](../components/slot.md) | Stores items             |
| Player storage  | Inventory   | 27 main + 9 hotbar  | Any item; see [Slot](../components/slot.md) | Your items               |

## Inputs

See [Slot](../components/slot.md) for clicks, drags, double clicks, number keys
and drop keys.

| Input                           | Effect                             |
| ------------------------------- | ---------------------------------- |
| Shift + click a container slot  | Moves the stack to your inventory  |
| Shift + click an inventory slot | Moves the stack into the container |
| E or Escape                     | Closes the screen                  |

The mouse wheel does nothing, and there is no text field.

## Tooltips, overlays, and hidden states

- Item tooltips are described in [Slot](../components/slot.md).
- A renamed container shows its custom name as the title.
- A locked container reports "(name) is locked!" instead of opening.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ChestScreen`, `ChestContainer`, `ChestBlock`, `ChestTileEntity`,
`TrappedChestBlock`, `TrappedChestTileEntity`, `BarrelBlock`,
`BarrelTileEntity`, `EnderChestBlock`, `ChestMinecartEntity`,
`ContainerMinecartEntity`; English language file for titles and messages.
