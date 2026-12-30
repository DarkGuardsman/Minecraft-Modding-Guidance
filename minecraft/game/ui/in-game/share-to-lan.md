# Open to LAN screen

Open it with "Open to LAN" in the [pause menu](pause-menu.md). It lets other
players on your local network join your single-player world.

![Open to LAN screen](../images/share-to-lan.png)

## Parts

| Part         | Label                      | Clickable states | Leads to / effect                                                |
| ------------ | -------------------------- | ---------------- | ---------------------------------------------------------------- |
| Title        | LAN World                  | Not clickable    | None                                                             |
| Heading      | Settings for Other Players | Not clickable    | None                                                             |
| Cycle button | Game Mode: (mode)          | Always           | Cycles Survival, Spectator, Creative, Adventure; starts Survival |
| Cycle button | Allow Cheats: ON/OFF       | Always           | Toggles cheats; starts OFF                                       |
| Button       | Start LAN World            | Always           | Opens the world to the network and closes the screen             |
| Button       | Cancel                     | Always           | Returns to the pause menu                                        |

See [cycle button](../components/cycle-button.md) and
[button](../components/button.md).

## Inputs

- Left click: activates a button.
- `Esc`: closes the screen and returns to the game.

## Tooltips, overlays, and hidden elements

- After "Start LAN World", chat shows "Local game hosted on port (number)" or
  "Unable to host local game".
- This screen has no hover tooltips.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ShareToLanScreen`, `Screen`, and `en_us.json`.
