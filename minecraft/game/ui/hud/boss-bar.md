# Boss bar

Boss bars appear at the top center of the screen when the server sends one, for
example for a boss fight.

![Boss bar](../images/boss-bar.png)

## Parts

| Part     | Label     | Clickable states                 | Leads to / effect                    |
| -------- | --------- | -------------------------------- | ------------------------------------ |
| Name     | Bar title | Not clickable; hidden by `F1`    | Names the bar                        |
| Bar      | None      | Not clickable; hidden by `F1`    | Filled part shows the current amount |
| Segments | None      | Not clickable; only on some bars | Marks that divide the bar            |

The server chooses each bar's color and segment style. Several bars stack
downward until they reach about one third of the screen height; further bars are
not drawn.

## Inputs

- `F1`: hides or shows the bars.
- No key or mouse action interacts with them.

## Tooltips, overlays, and hidden elements

- There are no tooltips.
- A bar can also ask the game to darken the sky, add fog or play boss music.

Unverified: which creatures and commands create bars. Checking the server code
would confirm it.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`BossOverlayGui` and `IngameGui`.
