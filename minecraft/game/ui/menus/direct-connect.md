# Direct connect

Joins a server by address without saving it to the list. Press `Direct Connect`
on the [server list](multiplayer.md).

![Direct connect screen](../images/direct-connect.png)

## Parts

| Part    | Label            | Type                                      | Clickable states                                            | Leads to / effect                            |
| ------- | ---------------- | ----------------------------------------- | ----------------------------------------------------------- | -------------------------------------------- |
| Address | `Server Address` | [text field](../components/text-field.md) | Focused; up to 128 characters; starts with the last address | Server to join                               |
| Join    | `Join Server`    | [button](../components/button.md)         | Disabled while the address is empty                         | [Connecting](connecting-and-disconnected.md) |
| Cancel  | `Cancel`         | button                                    | Enabled                                                     | [Server list](multiplayer.md)                |

## Inputs

- Enter in the address field joins.
- Escape goes to the title screen, not back to the server list.
- Tab moves the focus; Enter or Space presses a focused button.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. The screen title is `Direct Connect`.
- The address you typed is remembered when the screen closes, even after
  `Cancel`.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ServerListScreen`, `MultiplayerScreen`, and `en_us.json`.
