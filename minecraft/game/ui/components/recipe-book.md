# Recipe book

The recipe book is a side panel that lists unlocked recipes and fills the input
slots for you. Open it with the book button on the
[inventory](../containers/player-inventory.md),
[crafting table](../containers/crafting-table.md) or
[furnace, blast furnace and smoker](../containers/furnace.md) screens. Click the
button again to close it.

![The recipe book panel](../images/recipe-book.png)

## Parts

| Part               | Name/label         | Count and layout                | Accepts / clickable states                 | What it does or leads to                    |
| ------------------ | ------------------ | ------------------------------- | ------------------------------------------ | ------------------------------------------- |
| Book button        | Book icon          | 1, on the host screen           | Left click                                 | Opens or closes the panel                   |
| Search box         | Search field       | 1, top of the panel             | Typing, up to 50 characters                | Filters the recipes shown                   |
| Filter toggle      | See tooltips below | 1, right of the search box      | On or off                                  | Shows all recipes or only ones you can make |
| Category tabs      | Item icons         | Column on the left side         | One selected at a time                     | Picks the group of recipes                  |
| Recipe buttons     | Result item icon   | Up to 20 per page, 5 wide x 4   | Craftable or red-marked; one or several    | Places the recipe                           |
| Page arrows        | Arrows             | Back and forward                | Shown only when another page exists        | Turns the page                              |
| Page number        | Such as `1/3`      | Between the arrows              | Not clickable; shown for two or more pages | Shows the position                          |
| Alternatives popup | Small recipe grids | 4 or 5 per row                  | Craftable or red                           | Picks one of several recipes                |
| Ghost recipe       | Faded red items    | Over the input and result slots | Not clickable                              | Shows what is missing                       |

### Category tabs by screen

| Screen                    | Tabs                                                        |
| ------------------------- | ----------------------------------------------------------- |
| Inventory, crafting table | Search, Equipment, Building Blocks, Miscellaneous, Redstone |
| Furnace                   | Search, Food, Blocks, Miscellaneous                         |
| Blast furnace             | Search, Blocks, Miscellaneous                               |
| Smoker                    | Search, Food                                                |

The tabs show only icons; the names above describe their contents and are not
on-screen labels. The search tab has a compass icon. A non-search tab is hidden
when none of its recipes can be listed.

## Inputs

| Input                             | Effect                                                           |
| --------------------------------- | ---------------------------------------------------------------- |
| Left click a recipe               | Fills the input slots from your inventory                        |
| Shift + left click a recipe       | Fills the input slots with as many items as possible             |
| Right click a recipe with several | Opens the alternatives popup                                     |
| Left click in the popup           | Places that recipe; a click elsewhere closes the popup           |
| Left click a tab                  | Switches category and returns to the first page                  |
| Left click the filter toggle      | Switches between all and craftable recipes                       |
| Left click a page arrow           | Turns the page                                                   |
| T (chat key)                      | Moves typing focus to the search box                             |
| Typing in the search box          | Updates the list                                                 |
| Hold Ctrl                         | Stops the cycling of icons on recipe buttons and ghost items     |
| Escape                            | Closes the panel on a narrow window, otherwise closes the screen |

- While the search box has focus, keys such as E and the number keys go to the
  box.
- Mouse wheel scrolling does not turn pages.
- Spectators cannot use the panel.

## Tooltips, overlays, and hidden states

- A recipe button shows the result item's tooltip. When the button holds several
  recipes, the tooltip adds "Right Click for more".
- The filter toggle tooltip reads "Showing all", or "Showing craftable" (on
  crafting screens), "Showing smeltable" (furnace), "Showing blastable" (blast
  furnace) or "Showing smokable" (smoker).
- Choosing a recipe you cannot make shows a ghost recipe. Hovering a ghost item
  shows its tooltip. Using an input or result slot clears the ghost.
- A button that stands for several ingredients or results cycles through them.
- Newly unlocked recipes make their button and tab bounce briefly.
- On a narrow window (below 379 interface pixels wide), the panel covers the
  host screen, and choosing a recipe closes it.
- Whether the panel is open is remembered when you reopen a screen.
- Hidden joke: typing `excitedze` in the search box switches the game language
  to Pirate Speak.

## Sources

[Minecraft 1.14.4 client source](../../../../references/minecraft-client-source-1.14.4.md):
`RecipeBookGui`, `RecipeBookPage`, `RecipeWidget`, `RecipeOverlayGui`,
`RecipeTabToggleWidget`, `GhostRecipe`, `RecipeList`, `ClientRecipeBook`,
`RecipeBookCategories`, `FurnaceRecipeGui`, `BlastFurnaceRecipeGui`,
`SmokerRecipeGui`, `InventoryScreen`; English language file for tooltip text.
