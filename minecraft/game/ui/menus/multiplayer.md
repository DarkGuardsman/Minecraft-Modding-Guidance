# Multiplayer server list

`Play Multiplayer` lists saved servers and worlds found on your local network.
Reach it with `Multiplayer` on the [main menu](main-menu.md).

![Multiplayer server list](../images/multiplayer.png)

## Parts

| Part          | Label                                        | Type                                          | Clickable states                            | Leads to / effect                                        |
| ------------- | -------------------------------------------- | --------------------------------------------- | ------------------------------------------- | -------------------------------------------------------- |
| Saved servers | name, description, player count, signal bars | [list](../components/scrollable-list.md) rows | Selectable                                  | Select or join                                           |
| Scan row      | `Scanning for games on your local network`   | animated row                                  | Not joinable                                | None                                                     |
| LAN worlds    | `LAN World`, description, address            | list rows                                     | Selectable                                  | Join a [world opened to LAN](../in-game/share-to-lan.md) |
| Join          | `Join Server`                                | [button](../components/button.md)             | Enabled with a server or LAN world selected | [Connecting](connecting-and-disconnected.md)             |
| Direct        | `Direct Connect`                             | button                                        | Enabled                                     | [Direct connect](direct-connect.md)                      |
| Add           | `Add Server`                                 | button                                        | Enabled                                     | [Add server](add-server.md)                              |
| Edit          | `Edit`                                       | button                                        | Enabled with a saved server selected        | [Edit server](add-server.md)                             |
| Delete        | `Delete`                                     | button                                        | Enabled with a saved server selected        | [Delete confirmation](confirmation-dialogs.md)           |
| Refresh       | `Refresh`                                    | button                                        | Enabled                                     | Reloads and pings again                                  |
| Cancel        | `Cancel`                                     | button                                        | Enabled                                     | [Main menu](main-menu.md)                                |

## Inputs

- Click a row to select it; double-click to join. Enter joins the selection.
- F5 refreshes. Escape goes to the main menu.
- With the list focused, Up and Down move the selection.
- The mouse wheel scrolls.

## Tooltips, narration, overlays, and hidden elements

- Hovering a saved server's icon shows three clickable arrows where they apply:
  join (right half), move up (top left), and move down (bottom left). Holding
  Shift moves the server to the top or bottom.
- Signal bars [tooltip](../components/tooltip.md): the ping in ms,
  `Pinging...`, `(no connection)`, `Client out of date!`, or
  `Server out of date!`. A mismatched version shows in red in place of the
  player count.
- Hovering the player count shows the player list the server sends.
- `Can't resolve hostname` or `Can't connect to server` replaces the
  description when a ping fails.
- Forge only: a small icon under the signal bars tells whether the server is
  compatible. Its tooltip names it, for example
  `Compatible FML modded server` with the mod count,
  `Incompatible FML modded server` with a reason, or `Vanilla server`.
- LAN addresses show `(Hidden)` when server addresses are set to be hidden.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`MultiplayerScreen`, `ServerSelectionList`, `ClientHooks`, `en_us.json`, and the
Forge language file.
