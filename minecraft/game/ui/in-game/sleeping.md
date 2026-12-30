# Sleeping screen

This screen appears while your character is in a bed, if no other screen is
open. It is the [chat screen](chat.md) with a "Leave Bed" button added. It
closes by itself when you stop sleeping.

![Sleeping screen](../images/sleeping.png)

## Parts

| Part         | Label          | Clickable states | Leads to / effect                                       |
| ------------ | -------------- | ---------------- | ------------------------------------------------------- |
| Button       | Leave Bed      | Always           | Gets you out of bed ([button](../components/button.md)) |
| Chat line    | None on screen | Always focused   | Type messages and commands without leaving the bed      |
| Fade overlay | None           | Not clickable    | The view darkens while you sleep                        |

## Inputs

- `Esc`: leaves the bed.
- `Enter`: sends the typed text. The screen stays open and the line is cleared.
- Other chat keys work as on the [chat screen](chat.md).

## Tooltips, overlays, and hidden elements

- Chat suggestions and clickable chat text work as on the
  [chat screen](chat.md).
- The darkening is described in
  [Screen overlays](../hud/screen-overlays.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`SleepInMultiplayerScreen`, `ChatScreen`, `Minecraft`, `IngameGui`, and
`en_us.json`.
