# Statistics screen

Open it with "Statistics" in the [pause menu](pause-menu.md). It first shows
"Downloading statistics..." with a moving indicator, then three tables.

![Statistics screen](../images/statistics.png)

## Parts

| Part         | Label              | Clickable states                           | Leads to / effect                                     |
| ------------ | ------------------ | ------------------------------------------ | ----------------------------------------------------- |
| Title        | Statistics         | Not clickable                              | None                                                  |
| Tab button   | General            | Enabled                                    | Shows the general counters                            |
| Tab button   | Items              | Disabled when there are no item statistics | Shows the item table                                  |
| Tab button   | Mobs               | Disabled when there are no mob statistics  | Shows the mob list                                    |
| Table        | Rows               | Rows have no click action                  | A [scrollable list](../components/scrollable-list.md) |
| Column icons | Item table headers | Clickable                                  | Sorts by that column                                  |
| Button       | Done               | Enabled                                    | Returns to the pause menu                             |

All buttons are [buttons](../components/button.md).

### Tables

- General: one row per counter, with the name on the left and the value on the
  right.
- Items: an icon for each item or block you have a count for, then the columns
  "Times Mined", "Times Broken", "Times Crafted", "Times Used", "Picked Up" and
  "Dropped". `-` means the column does not apply.
- Mobs: each mob you have killed or been killed by, with two lines: "You killed
  (number) (mob)" or "You have never killed (mob)", and "(mob) killed you
  (number) time(s)" or "You have never been killed by (mob)".

## Inputs

- Left click: buttons and column icons.
- Mouse wheel or drag on the scroll bar: scrolls the table.
- `Esc`: closes the screen and returns to the game.

## Tooltips, overlays, and hidden elements

- Column sorting: the first click on a column icon sorts highest first, the
  second sorts lowest first, and the third removes the sort. An arrow marks the
  sorted column.
- Hovering a column icon shows the column name.
- Hovering an item icon shows the item name.
- In a single-player world that is not open to LAN, the game is paused once the
  tables have loaded, but not while they download.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`StatsScreen`, `IngameMenuScreen`, `Screen`, and `en_us.json`.
