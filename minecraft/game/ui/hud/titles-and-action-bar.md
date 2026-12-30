# Titles and action bar

The server or game can show large titles at the center of the screen and short
messages just above the hotbar area.

![Titles and action bar](../images/titles-and-action-bar.png)

## Parts

| Part       | Label        | Clickable states                                   | Leads to / effect                         |
| ---------- | ------------ | -------------------------------------------------- | ----------------------------------------- |
| Title      | Large text   | Not clickable; hidden by `F1`                      | Centered on screen                        |
| Subtitle   | Smaller text | Not clickable; shown only while a title is showing | Below the title                           |
| Action bar | One line     | Not clickable; hidden by `F1`                      | Above the hotbar, for about three seconds |

By default a title fades in for half a second, stays for three and a half
seconds, and fades out for one second. The sender can change these times. The
action bar message fades out during its last second.

## Inputs

- `F1`: hides or shows these messages.
- No key or mouse action interacts with them.

## Tooltips, overlays, and hidden elements

- There are no tooltips.
- When a music disc plays, the action bar shows "Now playing: (name)" in
  changing colors.
- The text background follows the text background options in
  [Accessibility settings](../menus/accessibility-settings.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`IngameGui`, `AccessibilityScreen`, and `en_us.json`.
