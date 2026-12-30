# Add or edit server

`Edit Server Info` is used both to add a server and to change one. Press
`Add Server` or `Edit` on the [server list](multiplayer.md).

![Add server screen](../images/add-server.png)

## Parts

| Part           | Label                    | Type                                          | Clickable states                                   | Leads to / effect                                          |
| -------------- | ------------------------ | --------------------------------------------- | -------------------------------------------------- | ---------------------------------------------------------- |
| Name           | `Server Name`            | [text field](../components/text-field.md)     | Focused; a new server starts as `Minecraft Server` | Name shown in the list                                     |
| Address        | `Server Address`         | text field                                    | Up to 128 characters; rejects invalid host names   | Server address                                             |
| Resource packs | `Server Resource Packs:` | [cycle button](../components/cycle-button.md) | `Enabled`, `Disabled`, `Prompt` (default)          | Whether the server's pack is used, refused, or asked about |
| Done           | `Done`                   | [button](../components/button.md)             | Disabled until both fields have text               | Saves; [server list](multiplayer.md)                       |
| Cancel         | `Cancel`                 | button                                        | Enabled                                            | [Server list](multiplayer.md)                              |

## Inputs

- Tab moves between fields and buttons; Enter or Space presses a focused button.
  Enter in a text field does not save.
- Escape goes to the title screen without saving.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- With `Prompt`, the server's pack opens a
  [resource pack prompt](confirmation-dialogs.md) when you join.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`AddServerScreen`, `ServerData`, and `en_us.json`.
