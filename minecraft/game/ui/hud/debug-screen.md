# Debug screen

Press `F3` to show or hide technical information about the game, your position
and what you are looking at. Its text is in English.

![Debug screen](../images/debug-screen.png)

## Parts

| Part              | Label                                           | Clickable states                          | Leads to / effect                                                                             |
| ----------------- | ----------------------------------------------- | ----------------------------------------- | --------------------------------------------------------------------------------------------- |
| Left column       | Text lines                                      | Not clickable                             | Version, server, position (`XYZ`, `Block`, `Chunk`, `Facing`), light, biome, local difficulty |
| Right column      | Text lines                                      | Not clickable                             | Java, memory, processor and display details                                                   |
| Targeted details  | Targeted Block, Targeted Fluid, Targeted Entity | Not clickable; when aiming at one         | Name, properties and tags                                                                     |
| Help line         | For help: press F3 + Q                          | Not clickable                             | Points to the shortcut list                                                                   |
| Profiler chart    | Pie chart                                       | Not clickable; opened with `Shift` + `F3` | Time spent by the game                                                                        |
| Frame time graphs | FPS and TPS graphs                              | Not clickable; opened with `Alt` + `F3`   | Frame times; tick times only when your game runs the world                                    |

With reduced debug information, position, facing and targeted details are
left out.

## Inputs

| Keys         | Effect                                                      |
| ------------ | ----------------------------------------------------------- |
| `F3`         | Shows or hides the screen (on release)                      |
| `F3` + `A`   | Reload chunks                                               |
| `F3` + `B`   | Show hitboxes                                               |
| `F3` + `C`   | Copy location as a teleport command; hold to crash the game |
| `F3` + `D`   | Clear chat                                                  |
| `F3` + `F`   | Raise render distance (`Shift` lowers it)                   |
| `F3` + `G`   | Show chunk boundaries                                       |
| `F3` + `H`   | Advanced item tooltips                                      |
| `F3` + `I`   | Copy data of the targeted block or entity                   |
| `F3` + `N`   | Switch between Creative and Spectator (needs permission)    |
| `F3` + `P`   | Toggle pause when the window loses focus                    |
| `F3` + `Q`   | List these shortcuts in chat                                |
| `F3` + `T`   | Reload resource packs                                       |
| `F3` + `Esc` | Pause without the pause menu, when pausing is possible      |
| `0` to `9`   | With the profiler chart open, moves through its sections    |

`F3` + `C` warns in chat and crashes the game after about 10 seconds.

## Tooltips, overlays, and hidden elements

- There are no tooltips.
- Most shortcuts confirm in chat with a "[Debug]:" message.
- The "Reduced Debug Info" setting is in
  [Chat Settings](../menus/chat-settings.md).
- While open, direction axes replace the [crosshair](crosshair.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`DebugOverlayGui`, `KeyboardListener`, `IngameGui`, `Minecraft`,
`ChatOptionsScreen`, and `en_us.json`.
