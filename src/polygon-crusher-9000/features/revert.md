# Compare and Revert

Your original is never at risk. Three controls decide what happens to it:
**Show Original**, **Revert** and the **Keep Original** option.

## Show Original

Select a result (or its original) and a **Show Original** button sits at the
very top of the panel. One click hides the result and shows the original;
the button then reads **Show Result**. It stays in place under the mouse, so
you can flick back and forth as often as you like. Only the viewport
visibility changes.

---

## Keep Original

**Checkbox** — default **on**

- **On:** after the crush, the original is **hidden** (eye icon off). It stays
  in the scene, so you can compare, or come back to it later.
- **Off:** the original is **deleted**. Only the crushed copy remains.

It's in the gear menu in the panel header (see [Options](../panel/options.md)).
It's hidden while [Make LODs](lods.md) is on, because LODs always keep the
original.

!!! warning
    With Keep Original off, there is nothing to go back to. Revert needs the
    original. The panel shows a red warning under the main button when it is
    off: "Keep Original off: original deleted" for Crush, "Keep Original
    off: no Revert" for Quadify. Right after the crush, Blender's Undo
    (Ctrl+Z) can still take it back.

## Revert

**Button**: beside **Crush Again** in Reduce (and under the button in the
Simple panel)

Revert deletes the **selected crushed object** and brings back its original:
the original is un-hidden and selected.

- Works on crushed copies and on LOD objects.
- Select the crushed object first, not the hidden original.
- You can select several crushed objects and revert them together.
- Greyed out when none of the selected objects has an original to go back to,
  and while a crush is running.
- Only available for crushes made with **Keep Original** on (or with LODs).
- Quadify keeps its source in the scene; with Keep Original on, Revert
  brings it back.

When it is done, Blender's status bar says how many objects were reverted.

## Keep and Try Again

In [Polish](../panel/polish.md), while the last run's result is selected:

- **Keep** deletes the hidden original once you're happy, so the scene holds
  only the new mesh. <kbd>Ctrl</kbd>+<kbd>Z</kbd> brings it back.
- **Try Again** brings the original back and runs again with the current
  settings. **Crush Again** in Reduce does the same.

### Where the link is kept

Each crushed object remembers its original, and this is saved in the .blend
file. Revert still works after you save and reopen. If you delete the original
yourself, the link is cleared and Revert is greyed out for that object.
