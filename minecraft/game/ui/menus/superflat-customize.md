# Superflat customization

`Superflat Customization` shows the layers of a flat world. Reach it from
[Create world](create-world.md): set `World Type:` to `Superflat`, then press
`Customize`.

![Superflat customization screen](../images/superflat-customize.png)

## Parts

| Part       | Label                      | Type                                                | Clickable states                   | Leads to / effect                                                |
| ---------- | -------------------------- | --------------------------------------------------- | ---------------------------------- | ---------------------------------------------------------------- |
| Layer list | `Layer Material`, `Height` | [scrollable list](../components/scrollable-list.md) | Rows selectable                    | Each row: item icon, block name, `Top - n`, `n`, or `Bottom - n` |
| Remove     | `Remove Layer`             | [button](../components/button.md)                   | Disabled until a layer is selected | Deletes the selected layer                                       |
| Presets    | `Presets`                  | button                                              | Enabled                            | [Superflat presets](superflat-presets.md)                        |
| Done       | `Done`                     | button                                              | Enabled                            | Keeps the layers; [Create world](create-world.md)                |
| Cancel     | `Cancel`                   | button                                              | Enabled                            | [Create world](create-world.md)                                  |

## Inputs

- Left click selects a layer. Right click does not.
- With the list focused (Tab), Up and Down move the selection.
- The mouse wheel scrolls.
- Escape goes to the title screen, not back to Create world.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. Water and lava layers use bucket icons.
- Selecting a layer narrates the item name.
- There is no button to add or reorder layers. Use
  [presets](superflat-presets.md), where the layer code is editable text.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`CreateFlatWorldScreen` and `en_us.json`.
