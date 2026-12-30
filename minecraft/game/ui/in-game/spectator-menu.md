# Spectator menu

In Spectator mode, a menu replaces the hotbar. Open it with a hotbar number key
or the middle mouse button. It does not stop the game or free the mouse pointer.

![Spectator menu](../images/spectator-menu.png)

## Parts

The pointer cannot click these slots; use the keys or buttons under
[Inputs](#inputs).

| Part          | Label                                                 | Selectable states                              | Leads to / effect                         |
| ------------- | ----------------------------------------------------- | ---------------------------------------------- | ----------------------------------------- |
| Prompt        | Press a key to select a command, and again to use it. | Shown when no slot is selected                 | None                                      |
| Top menu item | Teleport to Player                                    | Greyed out when there is nobody to teleport to | List of player heads                      |
| Top menu item | Teleport to Team Member                               | Greyed out when no team has online members     | List of teams                             |
| Player list   | Select a player to teleport to                        | Excludes spectators                            | Using a head teleports you to that player |
| Team list     | Select a team to teleport to                          | Teams without online members are greyed out    | Lists that team's players                 |
| Slot 1        | Previous Page                                         | Shown after the first page                     | Previous page                             |
| Slot 8        | Next Page                                             | Greyed out when there are no more entries      | Next page                                 |
| Slot 9        | Close Menu                                            | Always                                         | Closes the menu                           |
| Name line     | Selected item or player name                          | Not selectable                                 | Shown above the slots                     |

Enabled slots show the key that selects them.

## Inputs

- Hotbar keys `1` to `9`: opens the menu; then selects a slot. Press the same
  key again to use it.
- Middle mouse button: opens the menu, then uses the selected slot.
- Mouse wheel: with the menu open, moves the selection, skipping empty and
  greyed slots. With it closed, changes your flying speed.

## Tooltips, overlays, and hidden elements

- The menu starts to fade about three seconds after your last selection and
  closes after five seconds.
- The menu has no hover tooltips.
- `F1` hides the rest of the HUD but not the spectator slots.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`SpectatorGui`, `SpectatorMenu`, `BaseSpectatorGroup`, `TeleportToPlayer`,
`TeleportToTeam`, `PlayerMenuObject`, `IngameGui`, `MouseHelper`, `Minecraft`,
and `en_us.json`.
