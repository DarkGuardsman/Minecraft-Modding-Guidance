# Status effect icons

Icons for your active status effects appear in the top right corner.

![Status effect icons](../images/status-effects.png)

## Parts

| Part            | Label       | Clickable states                                                           | Leads to / effect           |
| --------------- | ----------- | -------------------------------------------------------------------------- | --------------------------- |
| Beneficial row  | Effect icon | Not clickable; top row                                                     | One icon per helpful effect |
| Harmful row     | Effect icon | Not clickable; second row                                                  | One icon per other effect   |
| Icon background | None        | Not clickable; ambient effects, such as from a beacon, use a different one | Marks an ambient effect     |

Effects set not to show an icon do not appear. There are no names, levels or
timers on the icons.

## Inputs

- `E`: opens the inventory. Unverified: what effect details are shown there,
  which was not read for this page.
- No key hides only these icons. They are still drawn when `F1` hides the rest
  of the HUD.

## Tooltips, overlays, and hidden elements

- There are no tooltips.
- A non-ambient icon blinks during the last 10 seconds of the effect.
- In demo mode the icons move down to make room for the demo timer.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`IngameGui`.
