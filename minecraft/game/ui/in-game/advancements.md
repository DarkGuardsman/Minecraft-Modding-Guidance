# Advancements screen

Open it with `L`, or with "Advancements" in the [pause menu](pause-menu.md). It
shows advancements as trees, one tab per tree.

![Advancements screen](../images/advancements.png)

## Parts

| Part             | Label                                          | Clickable states                                   | Leads to / effect                     |
| ---------------- | ---------------------------------------------- | -------------------------------------------------- | ------------------------------------- |
| Window title     | Advancements                                   | Not clickable                                      | None                                  |
| Tabs             | Tree icon                                      | Left click; shown when there is more than one tree | Switches the tree                     |
| Tree view        | Icons joined by lines                          | Drag with the left button                          | Pans the view when the tree is larger |
| Advancement icon | Item icon in a frame                           | Hover only                                         | Shows the detail box                  |
| Empty view       | There doesn't seem to be anything here... `:(` | Not clickable; shown when no tree is available     | None                                  |
| Page buttons     | `<` and `>`                                    | Shown when there are more tabs than one page holds | Changes the page of tabs              |
| Page number      | (page) / (pages)                               | Not clickable; shown with the page buttons         | None                                  |

A page holds up to 26 tabs: 8 above the window, 8 below, 5 left and 5 right. The
page buttons are [buttons](../components/button.md).

## Inputs

- `L` or `Esc`: closes the screen and returns to the game, even if you opened it
  from the pause menu.
- Left click: selects a tab or a page button.
- Left drag: pans the tree.

## Tooltips, overlays, and hidden elements

- Hovering a tab shows a [tooltip](../components/tooltip.md) with the tree name.
- Hovering an advancement shows a box with its title and description, and the
  rest of the view dims. The box flips sideways or upward to stay on screen.
- An advancement with more than one requirement also shows a counter such as
  `2/5` in that box.
- The frame and box look different once an advancement is earned. A partly
  completed one fills the title bar in proportion.
- Hidden advancements are not drawn until you earn them.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`AdvancementsScreen`, `AdvancementTabGui`, `AdvancementTabType`,
`AdvancementEntryGui`, `AdvancementProgress`, `Minecraft`, `GameSettings`, and
`en_us.json`.
