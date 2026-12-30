# Options

The settings hub. Reach it with `Options...` on the [main menu](main-menu.md) or
from the [pause menu](../in-game/pause-menu.md).

![Options screen](../images/options.png)

## Parts

| Part                         | Label                       | Type                                          | Clickable states                                                                                     | Leads to / effect                                   |
| ---------------------------- | --------------------------- | --------------------------------------------- | ---------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Field of view                | `FOV:`                      | [slider](../components/slider.md)             | 30 to 110; 70 reads `Normal`, 110 reads `Quake Pro`                                                  | Changes the view angle                              |
| Difficulty (in a world)      | `Difficulty:`               | [cycle button](../components/cycle-button.md) | `Peaceful`, `Easy`, `Normal`, `Hard`; disabled when locked, in hardcore, or when not in singleplayer | Sets the difficulty                                 |
| Difficulty lock (in a world) | padlock icon                | [icon button](../components/icon-button.md)   | Singleplayer, not hardcore; disabled once locked                                                     | [Lock confirmation](confirmation-dialogs.md)        |
| Realms (title screen only)   | `Realms Notifications:`     | cycle button                                  | ON, OFF                                                                                              | Realms icons on the main menu                       |
| Skin                         | `Skin Customization...`     | [button](../components/button.md)             | Enabled                                                                                              | [Skin customization](skin-customization.md)         |
| Sounds                       | `Music & Sounds...`         | button                                        | Enabled                                                                                              | [Music and sounds](music-and-sounds.md)             |
| Video                        | `Video Settings...`         | button                                        | Enabled                                                                                              | [Video settings](video-settings.md)                 |
| Controls                     | `Controls...`               | button                                        | Enabled                                                                                              | [Controls](controls.md)                             |
| Language                     | `Language...`               | button                                        | Enabled                                                                                              | [Language](language.md)                             |
| Chat                         | `Chat Settings...`          | button                                        | Enabled                                                                                              | [Chat settings](chat-settings.md)                   |
| Resource packs               | `Resource Packs...`         | button                                        | Enabled                                                                                              | [Resource packs](resource-packs.md)                 |
| Accessibility                | `Accessibility Settings...` | button                                        | Enabled                                                                                              | [Accessibility settings](accessibility-settings.md) |
| Done                         | `Done`                      | button                                        | Enabled                                                                                              | Returns to the previous screen                      |

## Inputs

- Escape saves and closes to the title screen, or to the game if you are in a
  world. It does not return to the pause menu.
- Click or drag the slider. When it is focused, Left and Right adjust it.
- Tab moves the focus; Enter or Space presses the focused button.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- The lock button is narrated as `Difficulty lock` with its state. Locking is
  permanent for that world.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`OptionsScreen`, `AbstractOption`, `Minecraft`, and `en_us.json`.
