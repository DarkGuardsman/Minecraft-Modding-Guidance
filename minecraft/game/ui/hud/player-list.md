# Player list

The player list appears at the top center while you hold `Tab`. It is not shown
in a single-player world with only one player, unless a scoreboard objective is
assigned to the list.

![Player list](../images/player-list.png)

## Parts

| Part        | Label            | Clickable states                                               | Leads to / effect                |
| ----------- | ---------------- | -------------------------------------------------------------- | -------------------------------- |
| Header      | Server text      | Not clickable; only if the server sends one                    | Message above the list           |
| Player head | Face image       | Not clickable; in your own world or on an encrypted connection | Identifies the player            |
| Name        | Player name      | Not clickable                                                  | Spectators are italic and dimmed |
| Score       | Number or hearts | Not clickable; only with a list objective                      | Not shown for spectators         |
| Ping icon   | Signal bars      | Not clickable                                                  | Connection delay                 |
| Footer      | Server text      | Not clickable; only if the server sends one                    | Message below the list           |

- Up to 80 players are listed, in columns of at most 20.
- Players are ordered with spectators last, then by team, then by name.
- The ping icon changes at 150, 300, 600 and 1000 milliseconds, and has a
  separate icon when the delay is unknown.

## Inputs

- Hold `Tab` (the "List Players" key): shows the list. Release to hide it.
- `F1`: hides the HUD, including the list.

## Tooltips, overlays, and hidden elements

- There are no tooltips, clicking or scrolling.
- When a score is shown as hearts and there is not enough room, it appears as a
  number.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`PlayerTabOverlayGui`, `IngameGui`, `GameSettings`, and `en_us.json`.
