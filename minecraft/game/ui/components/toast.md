# Toast

A small notice that slides in at the top right corner and leaves on its own.
Toasts cannot be clicked.

![A toast notice in the top right corner](../images/toast.png)

## Kinds

| Kind        | Title or content                                                         | Time on screen      |
| ----------- | ------------------------------------------------------------------------ | ------------------- |
| Advancement | "Advancement Made!", "Goal Reached!", or "Challenge Complete!" with icon | 5 seconds           |
| Recipe      | "New Recipes Unlocked!"                                                  | 5 seconds           |
| System      | Narrator changes, world backup results                                   | 5 seconds           |
| Tutorial    | A hint, sometimes with a progress bar                                    | Until the step ends |

- Up to five toasts show at once. Others wait in a queue.
- `F1` (hide interface) stops toasts from being drawn.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`ToastGui`, `AdvancementToast`, `RecipeToast`, `SystemToast`, `TutorialToast`.
