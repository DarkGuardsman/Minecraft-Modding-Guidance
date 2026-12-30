# Command block screen

This screen edits the command of a command block or a command block minecart.
The game's message for a refused use is "Must be an opped player in creative
mode".

![Command block screen](../images/command-block.png)

## Parts

| Part              | Label                         | Clickable states              | Leads to / effect                                              |
| ----------------- | ----------------------------- | ----------------------------- | -------------------------------------------------------------- |
| Title             | Set Console Command for Block | Not clickable                 | None                                                           |
| Command field     | Console Command               | Editable                      | The command to run ([text field](../components/text-field.md)) |
| Previous output   | Previous Output               | Read only                     | Last result, or `-` when output is not tracked                 |
| Output toggle     | `O` or `X`                    | Toggles                       | `O` keeps the last output; `X` does not                        |
| Mode (block)      | Impulse, Chain, Repeat        | Cycles Impulse, Chain, Repeat | Block type ([cycle button](../components/cycle-button.md))     |
| Condition (block) | Unconditional, Conditional    | Toggles                       | Whether the block is conditional                               |
| Trigger (block)   | Needs Redstone, Always Active | Toggles                       | Whether it needs redstone power                                |
| Button            | Done                          | Enabled                       | Saves and closes                                               |
| Button            | Cancel                        | Always                        | Closes without saving                                          |

See [button](../components/button.md). The minecart version has no mode,
condition or trigger buttons. On a command block, all buttons except "Cancel"
are disabled until the block's data arrives.

## Inputs

| Input         | Effect                                                    |
| ------------- | --------------------------------------------------------- |
| `Enter`       | Same as "Done"                                            |
| `Tab`         | Completes the command; repeat to cycle (`Shift` reverses) |
| `Up` / `Down` | Moves through the suggestion list                         |
| `Esc`         | Closes the suggestion list if open; otherwise cancels     |
| Mouse wheel   | Scrolls the suggestion list under the pointer             |
| Left click    | Buttons, fields and suggestions                           |

## Tooltips, overlays, and hidden elements

- Up to 7 suggestions show at once, some with hover tooltips. Command text is
  colored as on the [chat screen](chat.md#command-suggestions-and-colors).
- Below the command field, a hint shows the expected argument or an error.
- A leading `/` is accepted but not required.

Unverified: how the block or minecart is used to open this screen (right click)
and the permission check, which run outside the screen.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`AbstractCommandBlockScreen`, `CommandBlockScreen`,
`EditMinecartCommandBlockScreen`, `ClientPlayerEntity`, and `en_us.json`.
