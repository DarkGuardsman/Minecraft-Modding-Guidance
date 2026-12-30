# Demo screen

The demo help window is shown in demo mode when the game asks your client to
open it. It explains the basic controls.

No screenshot yet: this screen needs the game launched in demo mode.

## Parts

| Part    | Label                                           | Clickable states         | Leads to / effect                    |
| ------- | ----------------------------------------------- | ------------------------ | ------------------------------------ |
| Title   | Minecraft Demo Mode                             | Not clickable            | None                                 |
| Text    | Move by pressing the (keys) keys                | Not clickable            | Shows your movement keys             |
| Text    | Look around using the mouse                     | Not clickable            | None                                 |
| Text    | Jump by pressing the (key) key                  | Not clickable            | Shows your jump key                  |
| Text    | Use the (key) key to open your inventory        | Not clickable            | Shows your inventory key             |
| Summary | This demo will last 5 ingame days ... Have fun! | Not clickable            | States the length and hints          |
| Button  | Purchase Now!                                   | Disables after one click | Opens the store page in your browser |
| Button  | Continue Playing!                               | Always                   | Closes the window                    |

See [button](../components/button.md). The summary also says the demo lasts
about 1 hour and 40 minutes of real time and points to the advancements for
hints.

## Inputs

- Left click: activates a button.
- `Esc`: closes the window.

## Tooltips, overlays, and hidden elements

- A demo timer shows at the top right while playing; see
  [Screen overlays](../hud/screen-overlays.md#demo-timer).
- Demo mode also sends reminders to chat, including control tips.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`DemoScreen`, `ClientPlayNetHandler`, and `en_us.json`.
