# Main menu

The title screen. It appears after the game finishes loading, and when you leave
a world or back out of the menus that start from it.

![Main menu](../images/main-menu.png)

## Parts

| Part                  | Label                                        | Type                                        | Clickable states                              | Leads to / effect                                   |
| --------------------- | -------------------------------------------- | ------------------------------------------- | --------------------------------------------- | --------------------------------------------------- |
| Singleplayer          | `Singleplayer`                               | [button](../components/button.md)           | Enabled; hidden in the demo                   | [World selection](world-selection.md)               |
| Multiplayer           | `Multiplayer`                                | button                                      | Enabled; hidden in the demo                   | [Multiplayer](multiplayer.md)                       |
| Mods (Forge only)     | `Mods`                                       | button                                      | Enabled; hidden in the demo                   | [Mods list](forge-mod-list.md)                      |
| Realms                | `Minecraft Realms`                           | button                                      | Enabled; hidden in the demo                   | Opens the Realms screens (not documented here)      |
| Play demo             | `Play Demo World`                            | button                                      | Demo only                                     | Starts the demo world                               |
| Reset demo            | `Reset Demo World`                           | button                                      | Demo only; disabled until a demo world exists | [Delete confirmation](confirmation-dialogs.md)      |
| Language              | globe icon, no text                          | [icon button](../components/icon-button.md) | Enabled                                       | [Language](language.md)                             |
| Options               | `Options...`                                 | button                                      | Enabled                                       | [Options](options.md)                               |
| Quit                  | `Quit Game`                                  | button                                      | Enabled                                       | Closes the game                                     |
| Accessibility         | person icon, no text                         | icon button                                 | Enabled                                       | [Accessibility settings](accessibility-settings.md) |
| Copyright             | `Copyright Mojang AB. Do not distribute!`    | clickable text                              | Always; underlined on hover                   | [Credits](../in-game/win-screen.md)                 |
| Title logo            | Minecraft, Java Edition                      | image                                       | Not clickable                                 | None                                                |
| Splash text           | random yellow line                           | animated text                               | Not clickable                                 | None                                                |
| Version lines (Forge) | Forge, Minecraft, MCP, number of mods loaded | text                                        | Not clickable                                 | None                                                |
| Graphics warning      | `Old graphics card detected; ...`            | clickable text                              | Only on unsupported graphics hardware         | [Open link prompt](confirmation-dialogs.md)         |

## Inputs

- Escape does nothing on this screen.
- Tab and Shift+Tab move the focus between buttons. Enter or Space presses the
  focused button.
- Ctrl+B changes the narrator mode (see [Accessibility](../accessibility.md)).
- Left click presses a button or the clickable text.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. The two icon buttons are narrated as `Language` and
  `Accessibility`.
- The background is a slowly moving panorama. The menu fades in after startup.
- With a 1 in 10,000 chance, the logo is drawn with two letters swapped.
- When a mod update check finds something to report, an icon appears on the
  `Mods` button (Forge only). Forge can also show a status line above the
  copyright text, and a warning at the top of the screen for beta Forge builds.
- Realms can draw notification icons over the menu when `Realms Notifications`
  is on in [Options](options.md). Unverified: which icons appear.
- The demo variant replaces the Singleplayer, Multiplayer, Mods, and Realms
  buttons with the two demo buttons. Unverified: how the Forge version lines
  look in the demo.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`MainMenuScreen`, `ForgeHooksClient`, `BrandingControl`,
`NotificationModUpdateScreen`, `Screen`, and `en_us.json`.
