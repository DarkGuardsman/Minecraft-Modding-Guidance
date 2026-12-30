# Music and sounds

`Music & Sound Options` sets volumes and subtitles. Press `Music & Sounds...` on
[Options](options.md).

![Music and sounds screen](../images/music-and-sounds.png)

## Parts

Each volume is a [slider](../components/slider.md) from `OFF` to 100%. All are
enabled.

| Label                 | Type                                          | Controls                          |
| --------------------- | --------------------------------------------- | --------------------------------- |
| `Master Volume`       | wide slider                                   | All sound                         |
| `Music`               | slider                                        | Music                             |
| `Jukebox/Note Blocks` | slider                                        | Jukeboxes and note blocks         |
| `Weather`             | slider                                        | Weather                           |
| `Blocks`              | slider                                        | Block sounds                      |
| `Hostile Creatures`   | slider                                        | Hostile mobs                      |
| `Friendly Creatures`  | slider                                        | Other mobs                        |
| `Players`             | slider                                        | Player sounds                     |
| `Ambient/Environment` | slider                                        | Ambient sounds                    |
| `Voice/Speech`        | slider                                        | Voices                            |
| `Show Subtitles:`     | [cycle button](../components/cycle-button.md) | ON, OFF: on-screen sound captions |
| `Done`                | [button](../components/button.md)             | Returns to [Options](options.md)  |

## Inputs

- Click or drag a slider; Left and Right adjust a focused slider.
- Tab moves the focus; Enter or Space presses a focused button.
- Escape saves and closes to the title screen or the game, not to Options.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. Volume changes are saved immediately.
- See [Accessibility](../accessibility.md) for subtitles.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`OptionsSoundsScreen`, `SoundSlider`, and `en_us.json`.
