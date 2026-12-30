# Superflat presets

`Select a Preset` offers ready-made flat worlds and a text box holding the
preset code. Reach it with `Presets` on
[Superflat customization](superflat-customize.md).

![Superflat presets screen](../images/superflat-presets.png)

## Parts

| Part        | Label                                                        | Type                                                | Clickable states                                                                  | Leads to / effect                                                       |
| ----------- | ------------------------------------------------------------ | --------------------------------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Preset code | `Want to share your preset with someone? Use the below box!` | [text field](../components/text-field.md)           | Editable, up to 1230 characters                                                   | Starts with the current settings                                        |
| Preset list | `Alternatively, here's some we made earlier!`                | [scrollable list](../components/scrollable-list.md) | Rows selectable                                                                   | Clicking a row puts its code in the box                                 |
| Use         | `Use Preset`                                                 | [button](../components/button.md)                   | Enabled when a row is selected or the box has more than one character when opened | Applies the box text; [Superflat customization](superflat-customize.md) |
| Cancel      | `Cancel`                                                     | button                                              | Enabled                                                                           | [Superflat customization](superflat-customize.md)                       |

Layers from top to bottom:

| Preset           | Biome        | Layers                                             |
| ---------------- | ------------ | -------------------------------------------------- |
| Classic Flat     | Plains       | 1 grass block, 2 dirt, 1 bedrock                   |
| Tunnelers' Dream | Mountains    | 1 grass block, 5 dirt, 230 stone, 1 bedrock        |
| Water World      | Deep ocean   | 90 water, 5 sand, 5 dirt, 5 stone, 1 bedrock       |
| Overworld        | Plains       | 1 grass block, 3 dirt, 59 stone, 1 bedrock         |
| Snowy Kingdom    | Snowy tundra | 1 snow, 1 grass block, 3 dirt, 59 stone, 1 bedrock |
| Bottomless Pit   | Plains       | 1 grass block, 3 dirt, 2 cobblestone               |
| Desert           | Desert       | 8 sand, 52 sandstone, 3 stone, 1 bedrock           |
| Redstone Ready   | Desert       | 52 sandstone, 3 stone, 1 bedrock                   |
| The Void         | The void     | 1 air                                              |

## Inputs

- Click a row, or press Enter on the selected row when the list is focused, to
  fill the box.
- Up and Down move the selection; the mouse wheel scrolls the list.
- Escape goes to the title screen, not back to the previous screen.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. Each row has an item icon and narrates its name.
- Presets also set structures and features, which the list does not show.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`FlatPresetsScreen` and `en_us.json`.
