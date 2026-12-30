# Scoreboard sidebar

The sidebar appears at the right edge, centered vertically, when the server or
world puts a scoreboard objective there.

![Scoreboard sidebar](../images/scoreboard.png)

## Parts

| Part   | Label          | Clickable states              | Leads to / effect           |
| ------ | -------------- | ----------------------------- | --------------------------- |
| Title  | Objective name | Not clickable; hidden by `F1` | Names the list              |
| Rows   | Entry names    | Not clickable                 | Names, with team formatting |
| Scores | Red numbers    | Not clickable                 | The score of each entry     |

- Up to 15 entries are shown, those with the highest scores.
- Entries whose names start with `#` are not shown.
- If your team color has its own sidebar objective, it is shown instead of the
  general one.

## Inputs

- `F1`: hides or shows the sidebar.
- No key or mouse action interacts with it.

## Tooltips, overlays, and hidden elements

- There are no tooltips or scrolling.
- Scoreboard values can also appear in the [player list](player-list.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`IngameGui`.
