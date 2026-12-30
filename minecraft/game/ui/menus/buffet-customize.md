# Buffet customization

`Buffet world customization` picks the terrain generator and the single biome of
a Buffet world. Reach it from [Create world](create-world.md): set `World Type:`
to `Buffet`, then press `Customize`.

![Buffet customization screen](../images/buffet-customize.png)

## Parts

| Part       | Label                                                     | Type                                                | Clickable states                       | Leads to / effect                      |
| ---------- | --------------------------------------------------------- | --------------------------------------------------- | -------------------------------------- | -------------------------------------- |
| Generator  | `World generator:` under `Please select a generator type` | [cycle button](../components/cycle-button.md)       | `Surface`, `Caves`, `Floating Islands` | Sets the terrain shape                 |
| Biome list | `Please select a biome`                                   | [scrollable list](../components/scrollable-list.md) | Sorted by name                         | Selects the biome                      |
| Done       | `Done`                                                    | [button](../components/button.md)                   | Disabled until a biome is selected     | Saves; [Create world](create-world.md) |
| Cancel     | `Cancel`                                                  | button                                              | Enabled                                | [Create world](create-world.md)        |

## Inputs

- Left click selects a biome. With the list focused, Up and Down move.
- The mouse wheel scrolls the list.
- Escape goes to the title screen, not back to Create world.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips. Selecting a biome narrates its name.
- Earlier choices are restored when you open the screen again.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`CreateBuffetWorldScreen` and `en_us.json`.
