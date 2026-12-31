# Container classes

Which container and screen classes make up each vanilla inventory UI, what the
slots accept, and how to turn a slot into screen coordinates. For naming slot
indexes and transfer ranges, see [Containers](../containers.md).

Containers are in `net.minecraft.inventory.container`. Screens are listed with
their packages in [screen classes](screen-classes.md).

## Type, container, and screen mapping

"Own" is the number of non-player slots. Player slots are 27 main plus 9
hotbar.

| `ContainerType`         | Container               | Screen                   | Own       | Total         |
| ----------------------- | ----------------------- | ------------------------ | --------- | ------------- |
| `GENERIC_9X1` to `_9X6` | `ChestContainer`        | `ChestScreen`            | 9 per row | rows x 9 + 36 |
| `GENERIC_3X3`           | `DispenserContainer`    | `DispenserScreen`        | 9         | 45            |
| `ANVIL`                 | `RepairContainer`       | `AnvilScreen`            | 3         | 39            |
| `BEACON`                | `BeaconContainer`       | `BeaconScreen`           | 1         | 37            |
| `BLAST_FURNACE`         | `BlastFurnaceContainer` | `BlastFurnaceScreen`     | 3         | 39            |
| `BREWING_STAND`         | `BrewingStandContainer` | `BrewingStandScreen`     | 5         | 41            |
| `CRAFTING`              | `WorkbenchContainer`    | `CraftingScreen`         | 10        | 46            |
| `ENCHANTMENT`           | `EnchantmentContainer`  | `EnchantmentScreen`      | 2         | 38            |
| `FURNACE`               | `FurnaceContainer`      | `FurnaceScreen`          | 3         | 39            |
| `GRINDSTONE`            | `GrindstoneContainer`   | `GrindstoneScreen`       | 3         | 39            |
| `HOPPER`                | `HopperContainer`       | `HopperScreen`           | 5         | 41            |
| `LECTERN`               | `LecternContainer`      | `LecternScreen`          | 1         | 1             |
| `LOOM`                  | `LoomContainer`         | `LoomScreen`             | 4         | 40            |
| `MERCHANT`              | `MerchantContainer`     | `MerchantScreen`         | 3         | 39            |
| `SHULKER_BOX`           | `ShulkerBoxContainer`   | `ShulkerBoxScreen`       | 27        | 63            |
| `SMOKER`                | `SmokerContainer`       | `SmokerScreen`           | 3         | 39            |
| `CARTOGRAPHY`           | `CartographyContainer`  | `CartographyTableScreen` | 3         | 39            |
| `STONECUTTER`           | `StonecutterContainer`  | `StonecutterScreen`      | 2         | 38            |

The three furnace containers extend `AbstractFurnaceContainer`.

Containers without a `ContainerType`:

| Container                          | Screen                 | Slots                |
| ---------------------------------- | ---------------------- | -------------------- |
| `PlayerContainer`                  | `InventoryScreen`      | 46                   |
| `CreativeScreen.CreativeContainer` | `CreativeScreen`       | 45 grid + 9 hotbar   |
| `HorseInventoryContainer`          | `HorseInventoryScreen` | 2 + chest slots + 36 |

Horse chest slots are 3 rows by the animal's `getInventoryColumns()`, present
only for a chested horse. On the creative inventory tab the screen replaces the
grid with wrapped player slots (`CreativeScreen.CreativeSlot`).

## Slot order

Indexes are positions in `Container.inventorySlots`, in `addSlot` order. Own
slots come first, then main inventory, then hotbar. The exception:

| Container            | Order                                                              |
| -------------------- | ------------------------------------------------------------------ |
| `PlayerContainer`    | 0 result, 1-4 grid, 5-8 armor, 9-35 main, 36-44 hotbar, 45 offhand |
| `WorkbenchContainer` | 0 result, 1-9 grid, 10-36 main, 37-45 hotbar                       |

## Furnace-style menu slots

`FurnaceContainer`, `BlastFurnaceContainer`, and `SmokerContainer` use the
same three machine slots from `AbstractFurnaceContainer`, followed by the
player's main inventory and hotbar. Coordinates are relative to the GUI's top
left corner.

| Index | Role                       | Position or range             |
| ----- | -------------------------- | ----------------------------- |
| 0     | Input                      | (56, 17)                      |
| 1     | Fuel                       | (56, 53)                      |
| 2     | Result                     | (116, 35)                     |
| 3-29  | Player main inventory (27) | 9x3 grid, starting at (8, 84) |
| 30-38 | Player hotbar (9)          | 9 slots, starting at (8, 142) |

Slot 0 is a plain `Slot`: insertion does not check whether an item has a
recipe, so an item without a matching recipe can remain there without
smelting. Processing requires a recipe for that menu's type (`SMELTING`,
`BLASTING`, or `SMOKING`) and enough room in slot 2 for the result. Slot 1
accepts items with positive burn time or a bucket; a bucket is limited to one.
Slot 2 rejects insertion and is only for the recipe result.

## Slot restrictions

`Slot.isItemValid` controls insertion, `canTakeStack` removal, and
`getSlotStackLimit` or `getItemStackLimit` the count.

| Container or slot class                                           | Rule                                                              |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| `CraftingResultSlot`, `FurnaceResultSlot`, `MerchantResultSlot`   | No insertion                                                      |
| Output slots of anvil, cartography, grindstone, loom, stonecutter | No insertion                                                      |
| Anvil output                                                      | Taking needs a cost above 0, and enough levels unless creative    |
| `FurnaceFuelSlot`                                                 | Fuel or bucket; a bucket is limited to 1                          |
| `BeaconContainer.BeaconSlot`                                      | `isBeaconPayment()` items, limit 1                                |
| `BrewingStandContainer.PotionSlot` (0-2)                          | `canHoldPotion`, limit 1                                          |
| `BrewingStandContainer.IngredientSlot` (3)                        | `BrewingRecipeRegistry.isValidIngredient`                         |
| `BrewingStandContainer.FuelSlot` (4)                              | `isValidBrewingFuel`                                              |
| Enchantment slot 0 / 1                                            | Any item, limit 1 / lapis lazuli tag                              |
| Grindstone inputs                                                 | Damageable, enchanted, or enchanted book                          |
| Cartography slot 0 / 1                                            | Filled map / paper, map, or glass pane                            |
| Loom slots 0 / 1 / 2                                              | Banner / dye / banner pattern item                                |
| Horse slot 0 / 1                                                  | Saddle when empty and saddleable / `isArmor`, limit 1             |
| Player armor                                                      | `canEquip`, limit 1; binding curse blocks removal unless creative |
| `ShulkerBoxSlot`                                                  | No shulker boxes                                                  |

## Screen coordinates

`Slot.xPos` and `Slot.yPos` are relative to the container window's top left
corner. All values are in scaled GUI pixels.

```java
int left = screen.getGuiLeft() + slot.xPos;
int top = screen.getGuiTop() + slot.yPos;
double centerX = left + 8;
double centerY = top + 8;
```

`getGuiLeft`, `getGuiTop`, `getXSize`, `getYSize`, and `getSlotUnderMouse` are
Forge getters on `ContainerScreen`.

- `ContainerScreen.init` sets `guiLeft = (width - xSize) / 2` and
  `guiTop = (height - ySize) / 2`.
- A slot's hit box is 16x16 plus a 1 pixel border on each side
  (`isPointInRegion`). Disabled slots (`isEnabled()` false) are not selected.
- A click outside `xSize` by `ySize` with no slot under it uses slot id `-999`.
- With the recipe book open and the window wide enough,
  `RecipeBookGui.updateScreenPosition` moves `guiLeft` to
  `177 + (width - xSize - 200) / 2`.
- With active potion effects, `DisplayEffectsScreen` moves `guiLeft` to
  `160 + (width - xSize - 200) / 2`, unless `PotionShiftEvent` is cancelled.

Read `guiLeft` after `init` and after any of those changes; do not cache it.

## Window sizes

The default is `xSize` 176 and `ySize` 166.

| Screen             | Size                    |
| ------------------ | ----------------------- |
| `ChestScreen`      | 176 x (114 + rows x 18) |
| `HopperScreen`     | 176 x 133               |
| `ShulkerBoxScreen` | 176 x 167               |
| `BeaconScreen`     | 230 x 219               |
| `MerchantScreen`   | 276 x 166               |
| `CreativeScreen`   | 195 x 136               |

## Player inventory positions

The main inventory is a 9x3 grid and the hotbar a 9x1 row, both with 18 pixel
spacing.

| Container           | First column x | Main y                | Hotbar y              |
| ------------------- | -------------- | --------------------- | --------------------- |
| Most containers     | 8              | 84                    | 142                   |
| `ChestContainer`    | 8              | 103 + (rows - 4) x 18 | 161 + (rows - 4) x 18 |
| `HopperContainer`   | 8              | 51                    | 109                   |
| `MerchantContainer` | 108            | 84                    | 142                   |
| `BeaconContainer`   | 36             | 137                   | 195                   |

The creative grid starts at (9, 18) and its hotbar at y 112.

## Sources

[Minecraft 1.14.4 client source](../../../../../references/minecraft-client-source-1.14.4.md):
`ContainerType`, `Container`, `Slot`, `AbstractFurnaceContainer`,
`FurnaceContainer`, `BlastFurnaceContainer`, `SmokerContainer`,
`FurnaceFuelSlot`, `FurnaceResultSlot`, `AbstractFurnaceTileEntity`, each other
container and slot class named above, `ScreenManager`, `ContainerScreen`,
`DisplayEffectsScreen`, `RecipeBookGui`, `CreativeScreen`, `ChestScreen`,
`HopperScreen`, `ShulkerBoxScreen`, `BeaconScreen`, and `MerchantScreen`. Totals
are counted from the `addSlot` calls.
