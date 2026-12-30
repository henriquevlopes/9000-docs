# Anchor Manager 9000 — User Manual

*Version 2.7.5 · Adobe Substance 3D Painter 12.2 or newer*

Welcome, operator. You deleted a layer and somewhere down the stack a mask lost its anchor point. Painter won't tell you which one. Anchor Manager 9000 lists every anchor in your project, shows what links to it, and fixes the broken links in a couple of clicks.

![Picking a broken link, picking an anchor and pressing Link](store/anchormanager9000/manual/fix.gif)

---

## 1. Install (about 30 seconds)

1. Close Painter.
2. Unzip and copy the **AnchorManager9000** folder into:
    - Windows: `Documents\Adobe\Adobe Substance 3D Painter\python\plugins\`
    - macOS: `~/Documents/Adobe/Adobe Substance 3D Painter/python/plugins/` (not tested yet)
3. Start Painter, open the **Python** menu and tick **AnchorManager9000**. Painter remembers it.
4. Open the panel with the anchor button in the **9000** toolbar, next to Painter's Tools bar. Or use **Window > Views > Anchor Manager 9000**.

It docks like any other Painter panel.

**Updating from an older version?** Close Painter and replace the old folder with the new one.

**Toolbar gone after baking?** You have an older version. Painter 12.2 hides it in Baking mode and doesn't bring it back. Version 2.7.5 fixes that. Download it again from your Gumroad library.

---

## 2. Quick start: fix a broken link

1. Press **Rescan** (the round arrows next to Search).
2. Open the **Broken** tab, the one with the red icon.
3. Click a broken link on the left. Its **LINKS** column shows the name of the anchor it lost.
4. On the right, under **LINK TO**, double-click the anchor it should use. A green dot marks the best name match.

Done. One undo step, so **Ctrl+Z** takes it back.

---

## 3. The panel

![The All tab: anchors and links on the left, LINK TO on the right](store/anchormanager9000/manual/all.png)

### Tabs
The tabs are icons with a count. Hover one to see its name.

- **All**: every anchor and every link in the project, grouped by texture set.
- **Broken**: links to an anchor that no longer exists, in red.
- **Unused**: anchors nothing points to, with an orange dot.
- **History**: what you did in this panel.

### Buttons
- **Search**: shows only the rows whose name contains what you type.
- **Rescan** (or F5 while the panel has focus): reads the whole project again.
- **Expand / Collapse** (next to ANCHORS): one level per click. Hold Shift for all of them.
- **Stack view** (bottom left): rows in the same order as your layer stack.
- **Anchor view** (bottom left): each anchor with its links underneath.
- **New anchor** (bottom right): adds an anchor to the layer selected in Painter.

Click any row and Painter selects that layer in its Layers panel. The rows related to it light up softly.

---

## 4. Fix and change links

Pick a link on the left, then an anchor under **LINK TO**. Any of these links them:

- Double-click the anchor.
- Press Enter.
- Press the **Link** button.
- Right-click the anchor > **Link**.

![A broken link picked on the left, the suggested anchor with a green dot on the right](store/anchormanager9000/manual/broken.png)

- **Several at once**: select several broken links, then link them all to the same anchor.
- **Working links too**: pick a link that isn't broken to point it at another anchor.
- **Unlink**: right-click the link, or use the small button on its row.

The list only offers anchors that can work: the ones below the layer in the stack. An anchor above it would make a loop.

---

## 5. Move all links to another anchor

Two anchors doing the same job? Merge them.

1. Select the anchor you want to empty. The right side now says **MOVE LINKS TO**.
2. Pick the anchor that should take over.
3. Press **Move**.

All its links go in one undo step. The old anchor is now unused, so you can delete it.

![Moving the links of one anchor to another](store/anchormanager9000/manual/move.png)

---

## 6. Clean up unused anchors

Open the **Unused** tab.

- **Some of them**: select them and press the Delete key, or right-click > **Delete**.
- **All of them**: press **Remove unused**.

The links are read again right before anything is deleted, so an anchor you linked a moment ago stays. If an anchor you delete is in use, the panel asks first.

![The Unused tab with the Remove unused button](store/anchormanager9000/manual/unused.png)

**Watch out for paint strokes.** An anchor used only by paint strokes looks unused, because Painter doesn't tell plugins about those. Check before you remove.

---

## 7. Rename and add anchors

- **Rename one**: right-click > **Rename**, or double-click the anchor. Links, effects and groups can be renamed with right-click too.
- **Rename several**: select them, right-click > **Rename**, then fill in Find and Replace. You see the new names before you say yes. Leave Find empty to give them all one name plus a number.
- **Add one**: select a layer in Painter and press the **New anchor** button (bottom right). If the layer's mask is selected, the anchor goes on the mask. Then type its name.

Links always follow the new name.

![Renaming three anchors with Find and Replace](store/anchormanager9000/manual/rename.png)

---

## 8. History

The clock tab lists every change you made in the panel, newest first. Right-click one > **Revert** to undo that change and keep the work you did after it.

A few entries can't be reverted from here, such as a new anchor. For those, use Painter's own undo. The list empties when you close the project.

![The History tab](store/anchormanager9000/manual/history.png)

---

## 9. Good to know

- **Lost names**: Painter forgets which anchor a broken link used. The panel remembers it for you and keeps that list inside the project. Links that broke before you had the plugin are read once, layer by layer, on the first Rescan. Esc stops it.
- **Speed**: nothing runs while the panel is closed, except one quick look at the links when a project opens.
- **Changed something in Painter?** Names update on their own. For anything bigger, the panel asks you to press Rescan.

---

## 10. FAQ and troubleshooting

**I don't see the panel.**  
Open the **Python** menu and tick **AnchorManager9000**. Then use **Window > Views > Anchor Manager 9000**. Still nothing? Check the folder sits directly inside `python/plugins/`, not inside another folder.

**The anchor I want isn't in LINK TO.**  
It sits above that layer in the stack, so it can't be used there. Move the anchor's layer lower and press Rescan.

**A broken link says "Missing anchor" with no name.**  
Painter no longer had the name when the plugin first saw that link. You can still link it to any anchor in the list.

**New anchor does nothing.**  
Select a layer first. Anchors go on layers, not on groups.

**Can I undo a clean-up?**  
Yes. Each fix or delete is one undo step in Painter.

**Which Painter versions?**  
Substance 3D Painter 12.2 or newer. Tested on Windows. macOS is not tested yet.

---

## 11. Support

Found a bug, or stuck? Send me a message through Gumroad and I'll help. For a bug, please attach Painter's log file:

`%LOCALAPPDATA%\Adobe\Adobe Substance 3D Painter\log.txt`

All anchors safe. 🟧

*Adobe and Substance 3D Painter are trademarks of Adobe Inc. Anchor Manager 9000 is an independent plugin, not made by or affiliated with Adobe.*
