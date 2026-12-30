# Screen overlays

Screen overlays tint or cover the view to show your situation.

![Screen overlays](../images/screen-overlays.png)

## Parts

| Part              | Label                  | Clickable states (all are not clickable)            | Leads to / effect                             |
| ----------------- | ---------------------- | --------------------------------------------------- | --------------------------------------------- |
| Edge shading      | None                   | With fancy graphics                                 | Screen edges darken more in dark places       |
| World border tint | None                   | With fancy graphics, near the world border          | Red tint at the edges                         |
| Pumpkin blur      | None                   | First person, wearing a carved pumpkin              | Limits your view                              |
| Portal effect     | None                   | While in a Nether portal, without the Nausea effect | Purple portal animation that grows stronger   |
| Sleep fade        | None                   | While sleeping                                      | The view darkens                              |
| Inside a block    | None                   | Your head is inside a solid block                   | The block's texture, darkened, fills the view |
| Underwater        | None                   | Eyes under water; not in Spectator mode             | Water texture over the view                   |
| Fire              | None                   | While burning; not in Spectator mode                | Flames over the view                          |
| Demo timer        | Remaining time: (time) | Demo mode, top right                                | Changes to "Demo time's up!"                  |

## Demo timer

The demo timer shows the time left in demo mode. See also the
[demo screen](../in-game/demo-screen.md).

## Inputs

- `F5`: third-person views remove the pumpkin blur.
- `F1` does not remove the pumpkin blur, portal effect, sleep fade or demo
  timer. Unverified: its effect on the block, water and fire overlays.

## Tooltips, overlays, and hidden elements

- There are no tooltips.
- The red flash and tilt from taking damage are not covered here. Unverified:
  they are drawn outside the code read for this page.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`IngameGui`, `FirstPersonRenderer`, and `en_us.json`.
