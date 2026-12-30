# Widget classes

The controls used on screens, how they nest, how they receive input, and which
visible parts are not widgets. Gameplay behavior is described under
[components](../../../../game/ui/components/button.md).

## Class tree

Packages are under `net.minecraft.client.gui.widget` unless noted.

| Class                         | Extends          | Gameplay page                                                  |
| ----------------------------- | ---------------- | -------------------------------------------------------------- |
| `Widget`                      | `AbstractGui`    | none                                                           |
| `button.AbstractButton`       | `Widget`         | [button](../../../../game/ui/components/button.md)             |
| `button.Button`               | `AbstractButton` | [button](../../../../game/ui/components/button.md)             |
| `button.OptionButton`         | `Button`         | [cycle button](../../../../game/ui/components/cycle-button.md) |
| `button.ImageButton`          | `Button`         | [icon button](../../../../game/ui/components/icon-button.md)   |
| `button.LockIconButton`       | `Button`         | [icon button](../../../../game/ui/components/icon-button.md)   |
| `button.ChangePageButton`     | `Button`         | [page button](../../../../game/ui/components/page-button.md)   |
| `button.CheckboxButton`       | `AbstractButton` | [checkbox](../../../../game/ui/components/checkbox.md)         |
| `AbstractSlider`              | `Widget`         | [slider](../../../../game/ui/components/slider.md)             |
| `OptionSlider`, `SoundSlider` | `AbstractSlider` | [slider](../../../../game/ui/components/slider.md)             |
| `TextFieldWidget`             | `Widget`         | [text field](../../../../game/ui/components/text-field.md)     |
| `ToggleWidget`                | `Widget`         | none                                                           |

Screen-specific and Forge widgets:

| Class                                                               | Extends          |
| ------------------------------------------------------------------- | ---------------- |
| `BeaconScreen.Button` and its power, confirm, and cancel subclasses | `AbstractButton` |
| `MerchantScreen.TradeButton`                                        | `Button`         |
| `recipebook.RecipeTabToggleWidget`                                  | `ToggleWidget`   |
| `recipebook.RecipeWidget`, `RecipeOverlayGui.RecipeButtonWidget`    | `Widget`         |
| Forge `GuiButtonExt`, `GuiCheckBox`                                 | `Button`         |
| Forge `GuiSlider`, `GuiUnicodeGlyphButton`                          | `GuiButtonExt`   |

The Forge classes are in `net.minecraftforge.fml.client.config`.

## Lists

Lists are not `Widget` subclasses. See
[scrollable list](../../../../game/ui/components/scrollable-list.md).

| Class                                                                     | Extends              | Entries                |
| ------------------------------------------------------------------------- | -------------------- | ---------------------- |
| `list.AbstractList`                                                       | `FocusableGui`       | `AbstractListEntry`    |
| `list.ExtendedList`                                                       | `AbstractList`       | Selectable rows        |
| `list.AbstractOptionList`                                                 | `AbstractList`       | Rows that hold widgets |
| `list.KeyBindingList`                                                     | `AbstractOptionList` | Category and key rows  |
| `list.OptionsRowList`                                                     | `AbstractOptionList` | Option widget rows     |
| `list.AbstractResourcePackList` and its available and selected subclasses | `ExtendedList`       | Pack rows              |

Other `ExtendedList` subclasses are nested in or beside their screens:
`WorldSelectionList`, `ServerSelectionList`, the lists of `LanguageScreen`,
`CreateBuffetWorldScreen`, `CreateFlatWorldScreen`, `FlatPresetsScreen`, and
`StatsScreen`, and Forge's `GuiSlotModList` and `LoadingEntryList`. Forge's
`net.minecraftforge.client.gui.ScrollPanel` is a `FocusableGui` used for the mod
list's information panel. `SlotGui` is an older list base; no subclass of it
was found.

## Nesting

- `Screen.children()` returns the listeners registered on the screen.
- `addButton` adds a widget to both `buttons` and `children`. `Screen.render`
  draws only `buttons`.
- Text fields and lists are added to `children` directly, and the screen draws
  them itself.
- A list's `children()` returns its entries.
- `AbstractOptionList.Entry` implements `INestedGuiEventHandler`, so key and
  option rows expose their widgets through `children()`.
- `ExtendedList` entries are not containers of widgets.

## State

| Member                                | Meaning                                  |
| ------------------------------------- | ---------------------------------------- |
| `x`, `y`, `getWidth()`, `getHeight()` | Bounds in scaled GUI pixels              |
| `active`                              | False: drawn disabled and ignores clicks |
| `visible`                             | False: not drawn and ignores clicks      |
| `getMessage()`                        | Label text                               |
| `isFocused()`                         | Keyboard focus                           |
| `isHovered()`                         | True when hovered or focused             |

`TextFieldWidget` uses `getText`, `setText`, `setVisible`, and `setEnabled`.
`CheckboxButton` has `isChecked()`, and `ToggleWidget` has
`isStateTriggered()`.

## Input methods

The methods come from `IGuiEventListener`. See
[input](input-and-accessibility.md) for how events arrive.

| Method                    | Widget behavior                                                                                      |
| ------------------------- | ---------------------------------------------------------------------------------------------------- |
| `mouseClicked`            | `Widget`: left button, `active`, `visible`, inside bounds; plays the click sound and calls `onClick` |
| `mouseReleased`           | `Widget`: left button calls `onRelease`                                                              |
| `mouseDragged`            | `Widget`: left button calls `onDrag`                                                                 |
| `keyPressed`              | `AbstractButton`: Enter, keypad Enter, or Space calls `onPress`                                      |
| `keyPressed`              | `AbstractSlider`: Left and Right change the value                                                    |
| `keyPressed`, `charTyped` | `TextFieldWidget`: editing keys and typed text                                                       |
| `mouseScrolled`           | Lists scroll; some screens override it                                                               |
| `changeFocus`             | Toggles focus for `active` and `visible` widgets                                                     |

## Parts that are not child widgets

These cannot be found by walking `Screen.children()`:

- Container [slots](../../../../game/ui/components/slot.md).
- The internals of the
  [recipe book](../../../../game/ui/components/recipe-book.md). Crafting and
  inventory screens add the `RecipeBookGui` itself to `children`; its tabs,
  recipe buttons, and search field are held by the recipe book.
- Furnace screens' recipe book, which the screen forwards input to itself.
- Creative inventory tabs and scrollbar.
- Stonecutter recipe grid and loom pattern grid.
- Enchanting table offer rows.
- Advancement tabs and entries.
- Clickable text in chat, books, and the death screen.
- [Tooltips](../../../../game/ui/components/tooltip.md) and
  [toasts](../../../../game/ui/components/toast.md).

## Sources

[Minecraft 1.14.4 client source](../../../../../references/minecraft-client-source-1.14.4.md):
`Widget`, `AbstractButton`, `AbstractSlider`, `TextFieldWidget`,
`CheckboxButton`, `ToggleWidget`, `AbstractList`, `ExtendedList`,
`AbstractOptionList`, `KeyBindingList`, `OptionsRowList`, `Screen`,
`INestedGuiEventHandler`, `RecipeBookGui`, `CraftingScreen`, `InventoryScreen`,
`AbstractFurnaceScreen`, `CreativeScreen`, `StonecutterScreen`, `LoomScreen`,
`EnchantmentScreen`, `AdvancementsScreen`, and the Forge config widget classes.
