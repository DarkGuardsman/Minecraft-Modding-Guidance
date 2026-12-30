# Overlays, toasts, and tooltips

UI drawn without being a `Screen`: the in-game HUD, toasts, and tooltips.

## HUD classes

`net.minecraft.client.gui.IngameGui` draws the HUD. Forge's
`net.minecraftforge.client.ForgeIngameGui` extends it and posts overlay events.

| Class                         | Draws                                              | Gameplay page                                                                                    |
| ----------------------------- | -------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| `IngameGui`                   | Hotbar, status bars, crosshair, titles, scoreboard | [hotbar](../../../../game/ui/hud/hotbar.md), [scoreboard](../../../../game/ui/hud/scoreboard.md) |
| `NewChatGui`                  | Chat lines                                         | [chat overlay](../../../../game/ui/hud/chat-overlay.md)                                          |
| `overlay.BossOverlayGui`      | Boss bars                                          | [boss bar](../../../../game/ui/hud/boss-bar.md)                                                  |
| `overlay.DebugOverlayGui`     | Debug text                                         | [debug screen](../../../../game/ui/hud/debug-screen.md)                                          |
| `overlay.PlayerTabOverlayGui` | Player list                                        | [player list](../../../../game/ui/hud/player-list.md)                                            |
| `overlay.SubtitleOverlayGui`  | Sound subtitles                                    | [subtitles](../../../../game/ui/hud/subtitles.md)                                                |
| `SpectatorGui`                | Spectator menu                                     | [spectator menu](../../../../game/ui/in-game/spectator-menu.md)                                  |

The spectator menu receives mouse scroll and middle click from `MouseHelper`
while no screen is open.

## RenderGameOverlayEvent element types

`ForgeIngameGui` posts `RenderGameOverlayEvent.Pre` and `Post` around elements.
Cancelling `Pre` skips the element.

| `ElementType`                    | Element                        | Gameplay page                                                 |
| -------------------------------- | ------------------------------ | ------------------------------------------------------------- |
| `ALL`                            | Whole HUD                      | none                                                          |
| `HELMET`                         | Helmet-slot view overlay       | [screen overlays](../../../../game/ui/hud/screen-overlays.md) |
| `PORTAL`                         | Portal effect                  | [screen overlays](../../../../game/ui/hud/screen-overlays.md) |
| `VIGNETTE`                       | Edge darkening                 | [screen overlays](../../../../game/ui/hud/screen-overlays.md) |
| `CROSSHAIRS`                     | Crosshair and attack indicator | [crosshair](../../../../game/ui/hud/crosshair.md)             |
| `BOSSHEALTH`                     | All boss bars                  | [boss bar](../../../../game/ui/hud/boss-bar.md)               |
| `BOSSINFO`                       | One boss bar                   | [boss bar](../../../../game/ui/hud/boss-bar.md)               |
| `ARMOR`, `HEALTH`, `FOOD`, `AIR` | Status rows                    | [status bars](../../../../game/ui/hud/status-bars.md)         |
| `HEALTHMOUNT`, `JUMPBAR`         | Mount health, horse jump       | [status bars](../../../../game/ui/hud/status-bars.md)         |
| `EXPERIENCE`                     | Experience bar                 | [status bars](../../../../game/ui/hud/status-bars.md)         |
| `HOTBAR`                         | Hotbar                         | [hotbar](../../../../game/ui/hud/hotbar.md)                   |
| `TEXT`                           | HUD text lines                 | [debug screen](../../../../game/ui/hud/debug-screen.md)       |
| `DEBUG`                          | Debug screen                   | [debug screen](../../../../game/ui/hud/debug-screen.md)       |
| `FPS_GRAPH`                      | Frame time graph               | [debug screen](../../../../game/ui/hud/debug-screen.md)       |
| `CHAT`                           | Chat                           | [chat overlay](../../../../game/ui/hud/chat-overlay.md)       |
| `PLAYER_LIST`                    | Player list                    | [player list](../../../../game/ui/hud/player-list.md)         |
| `POTION_ICONS`                   | Effect icons                   | [status effects](../../../../game/ui/hud/status-effects.md)   |
| `SUBTITLES`                      | Subtitles                      | [subtitles](../../../../game/ui/hud/subtitles.md)             |

Subclasses of the event: `Text` (for `TEXT`), `Chat` (for `CHAT`), and
`BossInfo` (posted from `BossOverlayGui`).

Title, subtitle, and action bar text are drawn by `ForgeIngameGui.renderTitle`
and `renderRecordOverlay`; no element type of their own was found. See
[titles and action bar](../../../../game/ui/hud/titles-and-action-bar.md). They
are set with `IngameGui.displayTitle` and `setOverlayMessage`.

## Toasts

Classes are in `net.minecraft.client.gui.toasts`. See
[toasts](../../../../game/ui/components/toast.md).

| Class              | Role                                                                        |
| ------------------ | --------------------------------------------------------------------------- |
| `IToast`           | Interface; `getType()` identifies a toast, `Visibility` is `SHOW` or `HIDE` |
| `ToastGui`         | Queue and five visible positions; `add(IToast)`                             |
| `AdvancementToast` | Advancement completed; hides after 5000 ms                                  |
| `RecipeToast`      | Recipes unlocked; hides 5000 ms after its last update                       |
| `SystemToast`      | Title and message; hides after 5000 ms                                      |
| `TutorialToast`    | Tutorial hint; added and controlled by tutorial steps                       |

Get the queue with `Minecraft.getToastGui()`. The slide animation takes 600 ms.
Toasts are not listeners in any screen's `children()`.

## Tooltips

Tooltips are drawn each frame and are not widgets. See
[tooltips](../../../../game/ui/components/tooltip.md).

| Method                                       | Use                                                    |
| -------------------------------------------- | ------------------------------------------------------ |
| `Screen.renderTooltip(ItemStack, x, y)`      | Item tooltip                                           |
| `Screen.renderTooltip(String or List, x, y)` | Text tooltip                                           |
| `Screen.getTooltipFromItem(ItemStack)`       | Lines of an item tooltip                               |
| `ContainerScreen.renderHoveredToolTip`       | Tooltip of the hovered slot, only with an empty cursor |
| `Widget.renderToolTip`                       | Empty by default; some screen buttons override it      |
| `Screen.renderComponentHoverEffect`          | Hover text of chat components                          |

`Screen.renderTooltip` delegates to Forge's `GuiUtils.drawHoveringText`, which
posts `RenderTooltipEvent.Pre`, `Color`, `PostBackground`, and `PostText`.
`ItemTooltipEvent` lets a listener change item tooltip lines. F3+H toggles
advanced item tooltips.

## Sources

[Minecraft 1.14.4 client source](../../../../../references/minecraft-client-source-1.14.4.md):
`IngameGui`, `ForgeIngameGui`, `RenderGameOverlayEvent`, `BossOverlayGui`,
`MouseHelper`, `ToastGui`, `IToast`, `AdvancementToast`, `RecipeToast`,
`SystemToast`, `TutorialToast`, the tutorial step classes, `Screen`,
`ContainerScreen`, `Widget`, `GuiUtils`, `RenderTooltipEvent`,
`ForgeEventFactory`, and `KeyboardListener`.
