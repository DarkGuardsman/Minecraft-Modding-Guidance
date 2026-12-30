# Crosshair

The crosshair marks the center of the screen in first-person view.

![Crosshair](../images/crosshair.png)

## Parts

| Part              | Label | Clickable states                                                                                | Leads to / effect                     |
| ----------------- | ----- | ----------------------------------------------------------------------------------------------- | ------------------------------------- |
| Crosshair         | None  | Not clickable; first person only; hidden by `F1`                                                | Shows where you aim                   |
| Recharge meter    | None  | Not clickable; with "Crosshair" attack indicator, while recharging                              | Fills below the crosshair             |
| Attack ready icon | None  | Not clickable; with that setting, when charged and aimed at a living target, for slower weapons | Shows a full-strength attack is ready |
| Direction axes    | None  | Not clickable; while the [debug screen](debug-screen.md) is open                                | Replaces the crosshair                |

In Spectator mode the crosshair appears only when you aim at something that can
be opened, such as a container block or an entity with an inventory.

## Inputs

- `F5`: cycles the view; third-person views have no crosshair.
- `F3`: swaps the crosshair for direction axes, unless debug information is
  reduced.
- `F1`: hides the HUD.

## Tooltips, overlays, and hidden elements

- There are no tooltips.
- The "Attack Indicator" setting (Crosshair or Hotbar, or turned off) is in the
  video settings under [Options](../menus/options.md). The hotbar version is
  described in [Hotbar](hotbar.md).

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`IngameGui`, `Minecraft`, `VideoSettingsScreen`, and `en_us.json`.
