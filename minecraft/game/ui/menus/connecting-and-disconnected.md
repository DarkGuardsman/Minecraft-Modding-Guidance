# Connecting and disconnected

The connecting screen appears after you join a server. The disconnected screen
appears when a connection fails or ends.

![Connecting and disconnected screens](../images/connecting-and-disconnected.png)

## Parts

### Connecting

| Part   | Label                                                  | Type                              | Clickable states | Leads to / effect                     |
| ------ | ------------------------------------------------------ | --------------------------------- | ---------------- | ------------------------------------- |
| Status | `Connecting to the server...` and later login messages | text                              | Not clickable    | None                                  |
| Cancel | `Cancel`                                               | [button](../components/button.md) | Enabled          | Aborts; [server list](multiplayer.md) |

The language file also has `Logging in...`, `Negotiating...`, `Encrypting...`,
and `Joining world...`. Unverified: which of these show, and in what order.

### Disconnected

| Part   | Label                                                            | Type         | Clickable states | Leads to / effect             |
| ------ | ---------------------------------------------------------------- | ------------ | ---------------- | ----------------------------- |
| Title  | `Failed to connect to the server`, `Connection Lost`, or similar | text         | Not clickable    | None                          |
| Reason | for example `Server closed` or `The server is full!`             | wrapped text | Not clickable    | None                          |
| Back   | `Back to server list`                                            | button       | Enabled          | [Server list](multiplayer.md) |

## Inputs

- Escape does nothing on either screen.
- Tab focuses the button; Enter or Space presses it.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. While connecting, the narrator says `Joining` about
  every two seconds.
- An unreachable address shows `Unknown host` or the technical error text.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ConnectingScreen`, `DisconnectedScreen`, and `en_us.json`.
