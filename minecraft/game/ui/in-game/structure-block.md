# Structure block screen

This screen configures a structure block. The fields depend on its mode: Save,
Load, Corner or Data. The game does not pause while it is open.

![Structure block screen](../images/structure-block.png)

## Parts

### All modes

| Part         | Label                             | Clickable states     | Leads to / effect             |
| ------------ | --------------------------------- | -------------------- | ----------------------------- |
| Title        | Structure Block                   | Not clickable        | None                          |
| Mode button  | Save, Load, Corner or Data        | Cycles in that order | Changes the visible fields    |
| Mode summary | (mode) mode - (short description) | Not clickable        | Describes the current mode    |
| Button       | Done                              | Always               | Saves the settings and closes |
| Button       | Cancel                            | Always               | Closes without saving         |

The summaries are "write to file" (Save), "load from file" (Load), "placement
and size marker" (Corner) and "game logic marker" (Data).

### Fields by mode

| Part             | Label                         | Modes              | Clickable states / effect                                       |
| ---------------- | ----------------------------- | ------------------ | --------------------------------------------------------------- |
| Name field       | Structure Name                | Save, Load, Corner | Editable, up to 64 characters                                   |
| Three fields     | Relative Position             | Save, Load         | Editable x, y, z                                                |
| Three fields     | Structure Size                | Save               | Editable x, y, z                                                |
| Toggle           | Include entities: ON/OFF      | Save, Load         | Includes or ignores entities                                    |
| Toggle           | Show invisible blocks: ON/OFF | Save               | Display setting                                                 |
| Button           | DETECT                        | Save               | Under "Detect structure size and position:"; detects and closes |
| Button           | SAVE                          | Save               | Saves the structure and closes                                  |
| Two fields       | Structure Integrity and Seed  | Load               | Integrity value and seed                                        |
| Toggle           | Show bounding box: ON/OFF     | Load               | Display setting                                                 |
| Rotation buttons | `0`, `90`, `180`, `270`       | Load               | The current rotation is disabled                                |
| Mirror button    | `\|`, `< >`, `^ v`            | Load               | Cycles no mirror, left-right, front-back                        |
| Button           | LOAD                          | Load               | Loads the structure and closes                                  |
| Data field       | Custom Data Tag Name          | Data               | Editable, up to 128 characters                                  |

See [text field](../components/text-field.md),
[cycle button](../components/cycle-button.md) and
[button](../components/button.md).

## Inputs

- `Enter`: same as "Done".
- `Esc`: same as "Cancel".
- Left click: buttons and fields.

## Tooltips, overlays, and hidden elements

- Fields for other modes are hidden.
- A number that cannot be read is treated as 0 for positions, sizes and seed,
  and as 1 for integrity.
- "Cancel" restores the mirror, rotation, mode and the three toggles. Text typed
  in fields is discarded.
- The game has result messages such as "Structure saved as '(name)'", "Unable to
  detect structure size. Add corners with matching structure names" and
  "Structure '(name)' is not available". Unverified: where each is displayed.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`EditStructureScreen`, `StructureBlockTileEntity`, `ClientPlayerEntity`, and
`en_us.json`.
