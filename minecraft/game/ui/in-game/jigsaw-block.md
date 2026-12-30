# Jigsaw block screen

This screen configures a jigsaw block, which connects pieces of generated
structures. It has no title.

![Jigsaw block screen](../images/jigsaw-block.png)

## Parts

| Part       | Label            | Clickable states                                 | Leads to / effect              |
| ---------- | ---------------- | ------------------------------------------------ | ------------------------------ |
| Text field | Target pool:     | Editable, up to 128 characters                   | Name of the pool to connect to |
| Text field | Attachment type: | Editable, up to 128 characters                   | Name of the connection type    |
| Text field | Turns into:      | Editable, up to 256 characters                   | Block the jigsaw becomes       |
| Button     | Done             | Disabled while the first two names are not valid | Saves and closes               |
| Button     | Cancel           | Always                                           | Closes without saving          |

See [text field](../components/text-field.md) and
[button](../components/button.md).

## Inputs

- `Enter`: same as "Done", when "Done" is enabled.
- `Esc`: same as "Cancel".
- Left click: fields and buttons.

## Tooltips, overlays, and hidden elements

- This screen has no tooltips or hidden elements.
- In a single-player world that is not open to LAN, the game pauses while it is
  open.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`JigsawScreen`, `ClientPlayerEntity`, `Screen`, and `en_us.json`.
