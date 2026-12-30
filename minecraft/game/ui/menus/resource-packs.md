# Resource packs

`Select Resource Packs` chooses which packs are active and in what order. Press
`Resource Packs...` on [Options](options.md).

![Resource packs screen](../images/resource-packs.png)

## Parts

| Part      | Label                              | Type                                     | Clickable states                           | Leads to / effect                                      |
| --------- | ---------------------------------- | ---------------------------------------- | ------------------------------------------ | ------------------------------------------------------ |
| Available | `Available Resource Packs`         | [list](../components/scrollable-list.md) | Inactive packs                             | Click the icon to activate                             |
| Selected  | `Selected Resource Packs`          | list                                     | Active packs; higher entries take priority | Deactivate or reorder                                  |
| Folder    | `Open Resource Pack Folder`        | [button](../components/button.md)        | Enabled                                    | Opens the folder                                       |
| Hint      | `(Place resource pack files here)` | text                                     | Not clickable                              | None                                                   |
| Done      | `Done`                             | button                                   | Enabled                                    | Applies changes, reloads resources, returns to Options |

Each row shows the pack icon, its name, and up to two description lines.

## Inputs

- Click a pack's icon arrows to move it. Clicking the name does not move it.
- The mouse wheel scrolls the list under the pointer.
- Escape discards unapplied changes and goes to the title screen or the game.

## Tooltips, narration, overlays, and hidden elements

- Arrows appear only while hovering a row: activate on an available pack;
  deactivate, move up, and move down on a selected pack. Locked packs cannot be
  moved past, and some cannot be removed.
- A pack made for another version has a red background. Hovering it shows
  `Incompatible` with the reason.
- Activating such a pack asks
  `Are you sure you want to load this resource pack?` with `Yes` and `No`.
- There are no tooltips.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ResourcePacksScreen`, `AbstractResourcePackList`, and `en_us.json`.
