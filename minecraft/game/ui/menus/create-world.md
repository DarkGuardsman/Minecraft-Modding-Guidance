# Create world

`Create New World` has two views: the basic view and the world options view.
Reach it from [world selection](world-selection.md) with `Create New World` or
`Re-Create`.

![Create world screen](../images/create-world.png)

## Parts

### Basic view

| Part      | Label                             | Type                                          | Clickable states                                      | Leads to / effect                         |
| --------- | --------------------------------- | --------------------------------------------- | ----------------------------------------------------- | ----------------------------------------- |
| Name      | `World Name`, default `New World` | [text field](../components/text-field.md)     | Enabled; focused on open                              | `Will be saved in:` shows the folder name |
| Game mode | `Game Mode: ...`                  | [cycle button](../components/cycle-button.md) | Survival, Hardcore, Creative; disabled for Debug Mode | Shows a two-line description              |
| Options   | `More World Options...`           | [button](../components/button.md)             | Enabled                                               | Shows the world options view              |
| Create    | `Create New World`                | button                                        | Disabled while the name is empty                      | [Loads the new world](loading-screens.md) |
| Cancel    | `Cancel`                          | button                                        | Enabled                                               | [World selection](world-selection.md)     |

`Create New World` and `Cancel` stay visible in both views.

### World options view

| Part        | Label                          | Type         | Values and states                                                           | Effect                                                                       |
| ----------- | ------------------------------ | ------------ | --------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Seed        | `Seed for the world generator` | text field   | Blank means random                                                          | A number is used as is (0 means random); other text is converted to a number |
| Structures  | `Generate Structures:`         | cycle button | ON (default), OFF; hidden for Debug Mode                                    | Note: `Villages, dungeons etc`                                               |
| World type  | `World Type:`                  | cycle button | `Default`, `Superflat`, `Large Biomes`, `AMPLIFIED`, `Buffet`, `Debug Mode` | Changing it resets customization                                             |
| Customize   | `Customize`                    | button       | Only for Superflat and Buffet                                               | [Superflat](superflat-customize.md) or [Buffet](buffet-customize.md)         |
| Cheats      | `Allow Cheats:`                | cycle button | ON, OFF; disabled and OFF in Hardcore                                       | Note: `Commands like /gamemode, /experience`                                 |
| Bonus chest | `Bonus Chest:`                 | cycle button | ON, OFF (default); disabled and OFF in Hardcore                             | Adds a starting chest                                                        |
| Done        | `Done`                         | button       | Enabled                                                                     | Returns to the basic view                                                    |

## Inputs

- Escape leaves for the title screen without creating a world.
- Enter creates the world from either view, unless a button has the focus, in
  which case it presses that button. Enter does this even when the name is empty.
- Tab moves the focus. Space also presses a focused button.

## Tooltips, narration, overlays, and hidden elements

- There are no tooltips.
- `Debug Mode` only appears in the cycle if you hold Shift while clicking. It
  sets the game mode to Spectator and hides the other options.
- `AMPLIFIED` shows `Notice: Just for fun, requires beefy computer`.
- Cheats default to ON when you pick Creative, unless you already changed them.
- Mods can add world types (Forge only).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`CreateWorldScreen`, `WorldType`, and `en_us.json`.
