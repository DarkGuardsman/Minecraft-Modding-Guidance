# Screen classes

Every `Screen` subclass found in vanilla 1.14.4 and Forge, the matching
gameplay page, and how code opens it. Screens are shown with
`Minecraft.displayGuiScreen(screen)`.

Package area names:

| Area         | Package                                     |
| ------------ | ------------------------------------------- |
| gui          | `net.minecraft.client.gui`                  |
| screen       | `net.minecraft.client.gui.screen`           |
| inventory    | `net.minecraft.client.gui.screen.inventory` |
| advancements | `net.minecraft.client.gui.advancements`     |
| realms       | `net.minecraft.realms`                      |
| forge        | `net.minecraftforge.client.gui`             |
| fml          | `net.minecraftforge.fml.client.gui`         |
| fml config   | `net.minecraftforge.fml.client.config`      |

`displayGuiScreen(null)` is replaced by `MainMenuScreen` when no world is
loaded, or by `DeathScreen` when the player's health is zero or less (see
`Minecraft.displayGuiScreen`). The call also posts Forge's `GuiOpenEvent`.

## Base classes

| Class                        | Area      | Role                                    |
| ---------------------------- | --------- | --------------------------------------- |
| `Screen`                     | screen    | Base of every screen                    |
| `ContainerScreen`            | inventory | Base of slot screens                    |
| `DisplayEffectsScreen`       | gui       | Draws potion effects beside a container |
| `AbstractFurnaceScreen`      | inventory | Base of the three furnace screens       |
| `AbstractCommandBlockScreen` | screen    | Base of the two command screens         |

## Menus

| Class                     | Area   | Gameplay page                                                            | Opened by                                                  |
| ------------------------- | ------ | ------------------------------------------------------------------------ | ---------------------------------------------------------- |
| `MainMenuScreen`          | screen | [main menu](../../../../game/ui/menus/main-menu.md)                      | `Minecraft` startup and null-screen fallback               |
| `WorldSelectionScreen`    | screen | [world selection](../../../../game/ui/menus/world-selection.md)          | `MainMenuScreen` button                                    |
| `CreateWorldScreen`       | screen | [create world](../../../../game/ui/menus/create-world.md)                | `WorldSelectionScreen`, `WorldSelectionList`               |
| `CreateFlatWorldScreen`   | screen | [superflat](../../../../game/ui/menus/superflat-customize.md)            | `IForgeWorldType.onCustomizeButton`                        |
| `FlatPresetsScreen`       | screen | [presets](../../../../game/ui/menus/superflat-presets.md)                | `CreateFlatWorldScreen`                                    |
| `CreateBuffetWorldScreen` | screen | [buffet](../../../../game/ui/menus/buffet-customize.md)                  | `IForgeWorldType.onCustomizeButton`                        |
| `EditWorldScreen`         | screen | [edit world](../../../../game/ui/menus/edit-world.md)                    | `WorldSelectionList`                                       |
| `OptimizeWorldScreen`     | screen | [optimize world](../../../../game/ui/menus/optimize-world.md)            | `EditWorldScreen`, after a backup prompt                   |
| `MultiplayerScreen`       | screen | [multiplayer](../../../../game/ui/menus/multiplayer.md)                  | `MainMenuScreen`, disconnect from a server                 |
| `ServerListScreen`        | screen | [direct connect](../../../../game/ui/menus/direct-connect.md)            | `MultiplayerScreen`                                        |
| `AddServerScreen`         | screen | [add server](../../../../game/ui/menus/add-server.md)                    | `MultiplayerScreen` (add and edit)                         |
| `ConnectingScreen`        | screen | [connecting](../../../../game/ui/menus/connecting-and-disconnected.md)   | `MultiplayerScreen`, startup with a server set             |
| `DisconnectedScreen`      | screen | [disconnected](../../../../game/ui/menus/connecting-and-disconnected.md) | `ConnectingScreen`, client network handlers                |
| `DirtMessageScreen`       | screen | [loading screens](../../../../game/ui/menus/loading-screens.md)          | Shown while a level is saved                               |
| `DownloadTerrainScreen`   | screen | [loading screens](../../../../game/ui/menus/loading-screens.md)          | `ClientPlayNetHandler`                                     |
| `WorkingScreen`           | screen | [loading screens](../../../../game/ui/menus/loading-screens.md)          | `Minecraft`, `DownloadingPackFinder`, `WorldSelectionList` |
| `WorldLoadProgressScreen` | screen | [loading screens](../../../../game/ui/menus/loading-screens.md)          | `Minecraft` when starting a local server                   |
| `OptionsScreen`           | screen | [options](../../../../game/ui/menus/options.md)                          | `MainMenuScreen`, `IngameMenuScreen`                       |
| `VideoSettingsScreen`     | screen | [video](../../../../game/ui/menus/video-settings.md)                     | `OptionsScreen`                                            |
| `OptionsSoundsScreen`     | screen | [sounds](../../../../game/ui/menus/music-and-sounds.md)                  | `OptionsScreen`                                            |
| `ControlsScreen`          | screen | [controls](../../../../game/ui/menus/controls.md)                        | `OptionsScreen`                                            |
| `MouseSettingsScreen`     | screen | [mouse](../../../../game/ui/menus/mouse-settings.md)                     | `ControlsScreen`                                           |
| `LanguageScreen`          | screen | [language](../../../../game/ui/menus/language.md)                        | `OptionsScreen`, `MainMenuScreen`                          |
| `ChatOptionsScreen`       | screen | [chat settings](../../../../game/ui/menus/chat-settings.md)              | `OptionsScreen`                                            |
| `CustomizeSkinScreen`     | screen | [skin](../../../../game/ui/menus/skin-customization.md)                  | `OptionsScreen`                                            |
| `ResourcePacksScreen`     | screen | [resource packs](../../../../game/ui/menus/resource-packs.md)            | `OptionsScreen`                                            |
| `AccessibilityScreen`     | gui    | [accessibility](../../../../game/ui/menus/accessibility-settings.md)     | `OptionsScreen`, `MainMenuScreen`                          |
| `ConfirmScreen`           | screen | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)             | Many callers, with a boolean callback                      |
| `ConfirmOpenLinkScreen`   | screen | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)             | `Screen.handleComponentClicked`, menu link buttons         |
| `ConfirmBackupScreen`     | screen | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)             | `EditWorldScreen`, `WorldSelectionList`                    |
| `AlertScreen`             | screen | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)             | `WorldSelectionList`                                       |
| `ErrorScreen`             | screen | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)             | `WorldSelectionList` load failure                          |
| `MemoryErrorScreen`       | screen | none                                                                     | `Minecraft`                                                |

## In-game screens

| Class                            | Area         | Gameplay page                                                           | Opened by                                |
| -------------------------------- | ------------ | ----------------------------------------------------------------------- | ---------------------------------------- |
| `IngameMenuScreen`               | screen       | [pause](../../../../game/ui/in-game/pause-menu.md)                      | `Minecraft.displayInGameMenu`            |
| `ChatScreen`                     | screen       | [chat](../../../../game/ui/in-game/chat.md)                             | `Minecraft` chat and command keys        |
| `SleepInMultiplayerScreen`       | screen       | [sleeping](../../../../game/ui/in-game/sleeping.md)                     | `Minecraft` while the player sleeps      |
| `DeathScreen`                    | screen       | [death](../../../../game/ui/in-game/death-screen.md)                    | `ClientPlayNetHandler`, `Minecraft`      |
| `AdvancementsScreen`             | advancements | [advancements](../../../../game/ui/in-game/advancements.md)             | Advancements key, `IngameMenuScreen`     |
| `StatsScreen`                    | screen       | [statistics](../../../../game/ui/in-game/statistics.md)                 | `IngameMenuScreen`                       |
| `ShareToLanScreen`               | screen       | [open to LAN](../../../../game/ui/in-game/share-to-lan.md)              | `IngameMenuScreen`                       |
| `WinGameScreen`                  | screen       | [win screen](../../../../game/ui/in-game/win-screen.md)                 | `ClientPlayNetHandler`, `MainMenuScreen` |
| `DemoScreen`                     | screen       | [demo](../../../../game/ui/in-game/demo-screen.md)                      | `ClientPlayNetHandler`                   |
| `EditSignScreen`                 | screen       | [sign editor](../../../../game/ui/in-game/sign-editor.md)               | `ClientPlayerEntity.openSignEditor`      |
| `EditBookScreen`                 | screen       | [book and quill](../../../../game/ui/in-game/book-and-quill.md)         | `ClientPlayerEntity.openBook`            |
| `ReadBookScreen`                 | screen       | [written book](../../../../game/ui/in-game/written-book-and-lectern.md) | `ClientPlayNetHandler`                   |
| `LecternScreen`                  | screen       | [lectern](../../../../game/ui/in-game/written-book-and-lectern.md)      | `ScreenManager` factory                  |
| `CommandBlockScreen`             | screen       | [command block](../../../../game/ui/in-game/command-block.md)           | `ClientPlayerEntity`                     |
| `EditMinecartCommandBlockScreen` | screen       | [command block](../../../../game/ui/in-game/command-block.md)           | `ClientPlayerEntity`                     |
| `EditStructureScreen`            | screen       | [structure block](../../../../game/ui/in-game/structure-block.md)       | `ClientPlayerEntity`                     |
| `JigsawScreen`                   | screen       | [jigsaw block](../../../../game/ui/in-game/jigsaw-block.md)             | `ClientPlayerEntity`                     |

The spectator menu is not a `Screen`; see
[overlays](overlays-and-tooltips.md).

## Container screens

"Factory" means `ScreenManager` builds the screen for a `ContainerType` sent by
the server; see [container classes](container-classes.md).

| Class                    | Area      | Gameplay page                                                          | Opened by                          |
| ------------------------ | --------- | ---------------------------------------------------------------------- | ---------------------------------- |
| `InventoryScreen`        | inventory | [player inventory](../../../../game/ui/containers/player-inventory.md) | Inventory key                      |
| `CreativeScreen`         | inventory | [creative](../../../../game/ui/containers/creative-inventory.md)       | `InventoryScreen` in creative mode |
| `CraftingScreen`         | inventory | [crafting table](../../../../game/ui/containers/crafting-table.md)     | Factory                            |
| `ChestScreen`            | inventory | [chest](../../../../game/ui/containers/chest.md)                       | Factory                            |
| `ShulkerBoxScreen`       | inventory | [shulker box](../../../../game/ui/containers/shulker-box.md)           | Factory                            |
| `DispenserScreen`        | inventory | [dispenser](../../../../game/ui/containers/dispenser-and-dropper.md)   | Factory                            |
| `HopperScreen`           | screen    | [hopper](../../../../game/ui/containers/hopper.md)                     | Factory                            |
| `FurnaceScreen`          | inventory | [furnace](../../../../game/ui/containers/furnace.md)                   | Factory                            |
| `BlastFurnaceScreen`     | inventory | [furnace](../../../../game/ui/containers/furnace.md)                   | Factory                            |
| `SmokerScreen`           | inventory | [furnace](../../../../game/ui/containers/furnace.md)                   | Factory                            |
| `AnvilScreen`            | inventory | [anvil](../../../../game/ui/containers/anvil.md)                       | Factory                            |
| `EnchantmentScreen`      | screen    | [enchanting](../../../../game/ui/containers/enchanting-table.md)       | Factory                            |
| `BrewingStandScreen`     | inventory | [brewing stand](../../../../game/ui/containers/brewing-stand.md)       | Factory                            |
| `BeaconScreen`           | inventory | [beacon](../../../../game/ui/containers/beacon.md)                     | Factory                            |
| `MerchantScreen`         | inventory | [trading](../../../../game/ui/containers/villager-trading.md)          | Factory                            |
| `HorseInventoryScreen`   | inventory | [horse](../../../../game/ui/containers/horse-inventory.md)             | `ClientPlayNetHandler`             |
| `CartographyTableScreen` | inventory | [cartography](../../../../game/ui/containers/cartography-table.md)     | Factory                            |
| `GrindstoneScreen`       | screen    | [grindstone](../../../../game/ui/containers/grindstone.md)             | Factory                            |
| `LoomScreen`             | screen    | [loom](../../../../game/ui/containers/loom.md)                         | Factory                            |
| `StonecutterScreen`      | inventory | [stonecutter](../../../../game/ui/containers/stonecutter.md)           | Factory                            |

## Forge and Realms screens

| Class                         | Area       | Gameplay page                                                       | Opened by                                                             |
| ----------------------------- | ---------- | ------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `GuiModList`                  | fml        | [mod list](../../../../game/ui/menus/forge-mod-list.md)             | `MainMenuScreen` button                                               |
| `LoadingErrorScreen`          | fml        | [loading errors](../../../../game/ui/menus/forge-loading-errors.md) | `ClientModLoader`; extends `ErrorScreen`                              |
| `GuiNotification`             | fml        | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)        | `net.minecraftforge.fml.StartupQuery`                                 |
| `GuiConfirmation`             | fml        | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)        | `StartupQuery`; extends `GuiNotification`                             |
| `GuiAccessDenied`             | fml        | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)        | No construction site found (Unverified)                               |
| `GuiBackupFailed`             | fml        | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)        | No construction site found (Unverified)                               |
| `GuiMessageDialog`            | fml config | [dialogs](../../../../game/ui/menus/confirmation-dialogs.md)        | No construction site found (Unverified); extends `DisconnectedScreen` |
| `NotificationModUpdateScreen` | forge      | [main menu](../../../../game/ui/menus/main-menu.md)                 | Created by `MainMenuScreen` through its static `init`                 |
| `RealmsScreenProxy`           | realms     | none                                                                | Wraps a `RealmsScreen`                                                |

`RealmsBridge` and `DisconnectedRealmsScreen` extend `RealmsScreen`, not
`Screen`. The separate Realms client screens were not inspected (Unverified).

A mod's config screen is opened by `GuiModList` through
`ConfigGuiHandler.getGuiFactoryFor`.

`ResourceLoadProgressGui` is a `LoadingGui`, not a `Screen`. It is set with
`Minecraft.setLoadingGui`.

## Sources

[Minecraft 1.14.4 client source](../../../../../references/minecraft-client-source-1.14.4.md):
the classes in the tables, `Minecraft`, `ScreenManager`, `ClientPlayerEntity`,
`ClientPlayNetHandler`, `ClientLoginNetHandler`, `IForgeWorldType`,
`StartupQuery`, `ClientModLoader`, and `GameRenderer`. "Opened by" lists the
construction sites found by searching for `new <Class>` and `<Class>::new`.
