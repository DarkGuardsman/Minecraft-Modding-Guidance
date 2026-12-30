# Win screen

The win screen shows the end poem followed by the credits, scrolling upward over
a dark background. The game server tells your client when to show it. When it
finishes or you skip it, you respawn.

![Win screen](../images/win-screen.png)

## Parts

| Part             | Label                 | Clickable states | Leads to / effect                                    |
| ---------------- | --------------------- | ---------------- | ---------------------------------------------------- |
| Logo             | Minecraft title image | Not clickable    | Scrolls with the text                                |
| Poem and credits | Text                  | Not clickable    | Your player name appears where the text calls for it |

Parts of the poem are shown as constantly changing scrambled characters.

Unverified: the exact in-world action that triggers the screen (leaving the End
after defeating the Ender Dragon). Checking the server code or playing through
the End would confirm it.

## Inputs

- `Esc`: skips the rest and respawns you.

## Tooltips, overlays, and hidden elements

- There are no tooltips, buttons or scroll controls. The text scrolls at a fixed
  speed.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`WinGameScreen` and `ClientPlayNetHandler`.
