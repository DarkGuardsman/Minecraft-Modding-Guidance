# Input and accessibility

How mouse and keyboard events reach screens, how focus moves, and when the
narrator speaks.

## Mouse

`net.minecraft.client.MouseHelper` handles the window callbacks. While a screen
is open and no loading GUI is showing, it converts the cursor position to scaled
GUI pixels:

```java
double x = mouseX * mainWindow.getScaledWidth() / mainWindow.getWidth();
double y = mouseY * mainWindow.getScaledHeight() / mainWindow.getHeight();
```

| Event                   | Screen method                        | Forge hooks              |
| ----------------------- | ------------------------------------ | ------------------------ |
| Press                   | `mouseClicked(x, y, button)`         | GUI click pre and post   |
| Release                 | `mouseReleased(x, y, button)`        | GUI release pre and post |
| Move                    | `mouseMoved(x, y)`                   | none                     |
| Move with a button down | `mouseDragged(x, y, button, dx, dy)` | GUI drag pre and post    |
| Wheel                   | `mouseScrolled(x, y, delta)`         | GUI scroll pre and post  |

A `Pre` hook that returns true stops the screen method. A screen with
`passEvents` set also lets unhandled buttons reach key bindings.

Default delegation in `INestedGuiEventHandler`:

- A click goes to each child in order until one returns true. That child gets
  focus, and a left click starts dragging.
- A release goes to the child under the cursor.
- A drag goes to the focused child, for the left button only.
- A scroll goes to the child under the cursor.

The scroll delta is multiplied by the mouse wheel sensitivity option. With
discrete scrolling on, only its sign is used before multiplying. See
[mouse settings](../../../../game/ui/menus/mouse-settings.md).

## Keyboard

`net.minecraft.client.KeyboardListener` handles keys and characters.

| Event           | Screen method                           | Notes                                    |
| --------------- | --------------------------------------- | ---------------------------------------- |
| Press or repeat | `keyPressed(key, scanCode, modifiers)`  | Repeat only if repeat events are enabled |
| Release         | `keyReleased(key, scanCode, modifiers)` |                                          |
| Character       | `charTyped(character, modifiers)`       | Not sent while a loading GUI shows       |

Each has Forge pre and post hooks. Key codes are GLFW codes, for example 256 for
Escape and 258 for Tab. Fullscreen and screenshot keys are handled before the
screen. Typing text needs `charTyped`; a `keyPressed` call alone does not insert
a character in a `TextFieldWidget`.

By default, `keyPressed`, `keyReleased`, and `charTyped` go to the focused
child only.

## Focus and Tab navigation

- `Screen.keyPressed` closes the screen on Escape if `shouldCloseOnEsc()`.
- Tab moves focus forward and Shift+Tab backward, through `changeFocus`. At the
  end of the list, focus wraps.
- `changeFocus` walks `children()` in order and skips listeners that refuse
  focus, such as inactive or invisible widgets.
- Screens with an initial field call `setFocusedDefault`, for example chat, the
  anvil, and direct connect.
- `ContainerScreen.shouldCloseOnEsc` returns false; the screen handles Escape
  and the inventory key itself and calls `closeScreen`.

Screens that override `keyPressed` can change these rules.

## Container screen keys

With a slot hovered, `ContainerScreen` handles the hotbar keys (swap), pick
block (clone), and drop (with Control, the whole stack). Shift with a click
moves a stack.

## Narrator

The classes are `NarratorChatListener` and `NarratorStatus`. See
[accessibility settings](../../../../game/ui/menus/accessibility-settings.md).

- `Minecraft.displayGuiScreen` narrates the new screen's
  `getNarrationMessage()`, by default its title.
- `Widget.narrate` speaks an active widget after it is hovered or focused:
  750 ms after hover, 200 ms if focused. A label change schedules it again after
  250 ms. `isHovered()` includes focus.
- Control+B cycles the narrator option, except while a text field that accepts
  input is focused.
- Narration is skipped when the narrator is off or unavailable. The `CHAT`
  setting also skips screen and widget narration.

## Sources

[Minecraft 1.14.4 client source](../../../../../references/minecraft-client-source-1.14.4.md):
`MouseHelper`, `KeyboardListener`, `INestedGuiEventHandler`, `Screen`, `Widget`,
`ContainerScreen`, `TextFieldWidget`, `Minecraft`, and `NarratorChatListener`.
