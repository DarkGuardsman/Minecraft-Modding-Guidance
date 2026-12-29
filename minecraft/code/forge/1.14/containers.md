# Containers

Conventions for container menus, their backing inventories, and inventory-screen
layouts in Forge mods.

The core rule is the general one from
[Named constants](../../../../development/java/README.md#named-constants): do not
use magic numbers. Slot indexes, transfer ranges, and layout offsets are where
menus most often break it, so this page applies that rule to slots.

## Slot indexes and transfer ranges

- A menu slot index is its position in the menu's ordered slot list. A
  backing-inventory index is the index passed to the inventory or item handler.
  They may differ; use distinct, clearly named constants when they do.
- Give machine slots `private static final int` indexes named for their purpose,
  such as `MISSILE_SLOT_INDEX` or `BATTERY_SLOT_INDEX`. Use these names when
  adding or retrieving menu slots and when defining transfer ranges.
- Name the player-inventory start index, slot count, and end index. Derive
  related boundaries from the preceding slot or count rather than repeating
  numeric literals. For the standard player inventory, account for its 27
  main-inventory slots and 9 hotbar slots.
- Keep `mergeItemStack` ranges end-exclusive: the start is included and the end
  is not. Use a clearly named exclusive end index so the intended range is easy
  to review.
- When changing slot order or inventory size, update slot construction, transfer
  logic, and the relevant tests together. Check both directions of shift-click
  transfer and the boundary between machine and player slots.

### Avoiding magic numbers for slots

A shift-click handler written with literals hides what each number means, and
breaks silently when a slot is added or removed:

```java
// Unclear: why 2, and why 38?
if (slotIndex > 1) {
    mergeItemStack(stack, 0, 2, false);
} else {
    mergeItemStack(stack, 2, 38, false);
}
```

Naming each slot and deriving every boundary from the previous one states the
intent and updates the ranges automatically when the slot layout changes. For a
menu with two machine slots:

```java
private static final int INPUT_SLOT_INDEX = 0;
private static final int OUTPUT_SLOT_INDEX = INPUT_SLOT_INDEX + 1;
private static final int PLAYER_INVENTORY_START_SLOT_INDEX =
    OUTPUT_SLOT_INDEX + 1;
private static final int PLAYER_INVENTORY_SLOT_COUNT = 36;
private static final int PLAYER_INVENTORY_END_SLOT_INDEX_EXCLUSIVE =
    PLAYER_INVENTORY_START_SLOT_INDEX + PLAYER_INVENTORY_SLOT_COUNT;
```

The transfer logic then reads as the slots it moves between:

```java
if (slotIndex >= PLAYER_INVENTORY_START_SLOT_INDEX) {
    // Player inventory to machine slots
    mergeItemStack(
        stack, INPUT_SLOT_INDEX, PLAYER_INVENTORY_START_SLOT_INDEX, false);
} else {
    // Machine slots to player inventory
    mergeItemStack(
        stack,
        PLAYER_INVENTORY_START_SLOT_INDEX,
        PLAYER_INVENTORY_END_SLOT_INDEX_EXCLUSIVE,
        false);
}
```

## Screen layout

- Keep screen pixel coordinates distinct from slot indexes; a coordinate must
  never reuse a slot-index constant.
- Use descriptive constants for non-default or derived player-inventory offsets,
  and for machine-slot coordinates that are non-obvious or reused. Preserve the
  existing layout unless the UI change intentionally calls for different
  positions.
- When changing offsets or slot positions, update the corresponding
  screen-layout test so it verifies the visible menu arrangement.

## Focused tests

- Follow the general guidance in
  [Testing](../../../../development/testing/README.md) and
  [Forge 1.14 testing](testing.md).
- Keep each menu's tests focused on that menu. Place them with the related tile
  or menu tests rather than combining unrelated screens in one broad test class.
- Put reusable setup and assertions in a shared test helper; keep each screen's
  expected slots and behavior explicit in its own test.
- Cover the menu-specific slot layout and transfer behavior affected by a
  change.
