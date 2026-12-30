# Subtitles

Subtitles are text captions for sounds, shown in the bottom right corner when
the "Show Subtitles" setting is on.

![Subtitles](../images/subtitles.png)

## Parts

| Part            | Label             | Clickable states                                     | Leads to / effect                     |
| --------------- | ----------------- | ---------------------------------------------------- | ------------------------------------- |
| Caption         | Sound description | Not clickable; only for sounds that have a caption   | Names what you hear                   |
| Direction arrow | `<` or `>`        | Not clickable; when the sound is not in front of you | Points left or right toward the sound |

Captions stack upward. Each lasts three seconds and dims as it ages. A repeated
sound refreshes its caption instead of adding another.

## Inputs

- `F1`: hides the HUD, including subtitles.
- No key or mouse action interacts with them.

## Tooltips, overlays, and hidden elements

- There are no tooltips.
- Turn them on with "Show Subtitles" in
  [Accessibility settings](../menus/accessibility-settings.md) or the sound
  settings under [Options](../menus/options.md). See also
  [Accessibility](../accessibility.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`SubtitleOverlayGui`, `IngameGui`, `AccessibilityScreen`, `OptionsSoundsScreen`,
and `en_us.json`.
