# UI testing notes

How to locate UI elements in a running client, and which fields a UI test case
records. General test guidance is in [Forge 1.14 testing](../testing.md).

## Found through `Screen.children()`

Walk `children()`, and recurse into any child that implements
`INestedGuiEventHandler`.

| Element                                      | How to identify it                         |
| -------------------------------------------- | ------------------------------------------ |
| Buttons added with `addButton`               | Class and `getMessage()`                   |
| Sliders, checkboxes                          | Class and `getMessage()`                   |
| Image, lock, and page buttons                | Class and position; the label can be empty |
| Text fields                                  | Order in `children()`                      |
| Lists                                        | Class                                      |
| Key binding and option row widgets           | Recurse list, then row                     |
| List entries (world, server, language, pack) | The list's `children()`                    |

Compare labels using translation keys resolved in the active language, not
literal English text.

## Located by computed geometry

| Element                               | Geometry source                                                                              |
| ------------------------------------- | -------------------------------------------------------------------------------------------- |
| Container slots                       | `guiLeft`, `guiTop`, `Slot.xPos`, `Slot.yPos`; see [container classes](container-classes.md) |
| `ExtendedList` rows                   | List bounds, item height, and scroll amount                                                  |
| Recipe book contents                  | Recipe book position                                                                         |
| Creative tabs and scrollbar           | `guiLeft`, `guiTop`, fixed offsets                                                           |
| Stonecutter, loom, enchanting choices | `guiLeft`, `guiTop`, fixed offsets                                                           |
| Advancement tabs and entries          | Window position and scroll offset                                                            |
| Clickable text                        | Text layout                                                                                  |

Row and grid helpers such as `AbstractList.getRowTop` are protected. Tooltips,
toasts, and HUD elements have no listener; check the state that produces them or
compare rendered output.

## Timing and layout

- `init` rebuilds widgets, including on resize, so look elements up again after
  a screen change or resize.
- Bounds depend on window size and GUI scale. Record both, or compute positions
  at run time.
- Container contents arrive from the server, so wait for them before asserting.
- A list entry outside the visible area needs scrolling first.

## Test catalog record

| Field           | Content                                                                 |
| --------------- | ----------------------------------------------------------------------- |
| Screen id       | Screen class name, plus `ContainerType` for containers                  |
| Entry route     | Actions from a known state that open the screen                         |
| Element         | Kind and locator: label key, child order, slot index, or geometry       |
| States          | Default, hovered, focused, disabled, hidden, filled, empty              |
| Inputs          | Click, drag, scroll, key, or typed text, with modifiers                 |
| Expected result | Observable change: screen, widget state, slot contents, or saved option |

Example:

| Field           | Value                          |
| --------------- | ------------------------------ |
| Screen id       | `AnvilScreen` / `ANVIL`        |
| Entry route     | Use an anvil block             |
| Element         | Output slot, menu slot index 2 |
| States          | Filled, not enough levels      |
| Inputs          | Left click                     |
| Expected result | The stack stays in the slot    |

## Sources

[Minecraft 1.14.4 client source](../../../../../references/minecraft-client-source-1.14.4.md):
`Screen`, `INestedGuiEventHandler`, `AbstractList`, `AbstractOptionList`,
`ContainerScreen`, `RepairContainer`, `RecipeBookGui`, `CreativeScreen`,
`StonecutterScreen`, `LoomScreen`, `EnchantmentScreen`, and
`AdvancementsScreen`. The catalog fields are a proposed convention, not derived
from the source.
