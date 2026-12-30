# Death screen

The death screen appears when your character dies. It tints the view red, does
not pause the game, and cannot be closed with `Esc`.

![Death screen](../images/death-screen.png)

## Parts

| Part                      | Label           | Clickable states                       | Leads to / effect                                              |
| ------------------------- | --------------- | -------------------------------------- | -------------------------------------------------------------- |
| Title                     | You died!       | Not clickable                          | In Hardcore worlds the title is "Game over!"                   |
| Death message             | Cause of death  | Only parts that link to a web address  | Shown when the game sends one                                  |
| Score                     | Score: (number) | Not clickable                          | The number is yellow                                           |
| Button (normal)           | Respawn         | Disabled for about one second, then on | Respawns you                                                   |
| Button (normal)           | Title screen    | Disabled for about one second, then on | Opens the quit confirmation below                              |
| Button (Hardcore)         | Spectate world  | Disabled for about one second, then on | Respawns you                                                   |
| Button (Hardcore, local)  | Delete world    | Disabled for about one second, then on | Leaves the world for the [main menu](../menus/main-menu.md)    |
| Button (Hardcore, server) | Leave server    | Disabled for about one second, then on | Disconnects and goes to the [main menu](../menus/main-menu.md) |

All buttons are [buttons](../components/button.md).

The "Title screen" button opens a
[confirmation](../menus/confirmation-dialogs.md) asking "Are you sure you want
to quit?", with "Title screen" and "Respawn". Its buttons also start disabled
for about one second.

Unverified: whether "Delete world" removes the saved world from disk. The client
screen only disconnects; checking the server code or testing a Hardcore world
would confirm it.

## Inputs

- Left click: activates a button or a web link in the death message.
- `Esc`: does nothing.

## Tooltips, overlays, and hidden elements

- Parts of the death message with hover text show a
  [tooltip](../components/tooltip.md) when you point at them.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`DeathScreen`, `ClientPlayNetHandler`, and `en_us.json`.
