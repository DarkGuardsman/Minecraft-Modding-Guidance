# Optimize world

Converts all of a world's stored data to the current format. Press
`Optimize World` on [Edit world](edit-world.md), then answer the prompt to reach
the progress screen.

![Optimize world screen](../images/optimize-world.png)

## Parts

### Prompt

The prompt is titled `Optimize world` and warns that this can take very long and
that the world will no longer work in older versions.

| Part   | Label                    | Type                                  | Clickable states     | Leads to / effect           |
| ------ | ------------------------ | ------------------------------------- | -------------------- | --------------------------- |
| Cache  | `Erase cached data`      | [checkbox](../components/checkbox.md) | Unchecked by default | Also erases cached data     |
| Backup | `Backup and load`        | [button](../components/button.md)     | Enabled              | Backs up, then optimizes    |
| Skip   | `I know what I'm doing!` | button                                | Enabled              | Optimizes without a backup  |
| Cancel | `Cancel`                 | button                                | Enabled              | [Edit world](edit-world.md) |

### Progress screen

| Part   | Label                                                                               | Type         | Clickable states              | Leads to / effect                            |
| ------ | ----------------------------------------------------------------------------------- | ------------ | ----------------------------- | -------------------------------------------- |
| Title  | `Optimizing World '<name>'`                                                         | text         | Not clickable                 | None                                         |
| Status | `Counting chunks...`, `Upgrading all chunks...`, `Finishing up...`, or `Failed! :(` | text         | Not clickable                 | None                                         |
| Counts | `Upgraded chunks:`, `Skipped chunks:`, `Total chunks:`                              | text         | Shown once chunks are counted | None                                         |
| Bar    | colored per dimension, with percentage                                              | progress bar | Not clickable                 | None                                         |
| Cancel | `Cancel`                                                                            | button       | Enabled                       | Stops; [world selection](world-selection.md) |

When it finishes, you return to the world list.

## Inputs

- Escape on the prompt returns to Edit world.
- Escape on the progress screen stops optimizing and goes to the title screen.
- Tab moves the focus; Enter or Space presses or toggles the focused control.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- The backup button says `load`, although here it optimizes.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`EditWorldScreen`, `ConfirmBackupScreen`, `OptimizeWorldScreen`, and
`en_us.json`.
