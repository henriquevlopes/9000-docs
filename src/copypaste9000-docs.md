# Copy Paste 9000 — User Manual

*Version 2.0.16 · 3ds Max 2024+ · Maya 2022+ · Blender 4.2+*

Hello, operator. Copy Paste 9000 is a clipboard between 3ds Max, Maya and Blender. Select, **Copy**, switch app, **Paste**. Shape, hard edges, live subdivision, UVs, materials and names arrive as you built them. No FBX export dialogs, no smoothing group clean-up.

Works in every direction: Max ↔ Maya ↔ Blender, and Max to Max too.

---

## 1. Install (one script, all apps)

1. Unzip the download.
2. Right-click **install.ps1** > **Run with PowerShell**. It finds every installed version of Max, Maya and Blender.
3. Restart each app once.

Then, per app:

- **3ds Max**: go to **Customize > Customize User Interface**, category **9000 Toolkit**. Drag **CP9: Copy**, **CP9: Paste** and **CP9: Menu** onto a toolbar, quad menu or hotkey. In Max 2024 they're also in the viewport's right-click menu from the start.
- **Maya**: a **Toolkit9000** shelf appears with Copy, Paste and Menu buttons. Hotkeys: **Ctrl+Shift+C** (copy) and **Ctrl+Shift+V** (paste).
- **Blender**: Edit > Preferences > Add-ons, enable **CopyPaste9000**. It lives in the sidebar (N) under the **CopyPaste9000** tab and in the right-click menu. Hotkeys: **Ctrl+Shift+C** (copy) and **Ctrl+Shift+V** (paste).

**Updating?** Do the same with the new download. If an older installer stopped with red text, 2.0.16 fixes that. It also leaves your own Maya `userSetup.py` alone and only adds one line to it.

To uninstall: right-click **uninstall.ps1** > **Run with PowerShell**.

---

## 2. Quick start

1. In app A, select your objects.
2. **Copy** (CP9: Copy / Ctrl+Shift+C / the Copy button).
3. Switch to app B.
4. **Paste**.

Paste has no options. It reads what you copied last and does the right thing. If a copy fails, it tells you, and there's nothing old left to paste by mistake.

---

## 3. The Settings panel

Open it with **CP9: Menu** (Max), the **Menu** button on the **Toolkit9000** shelf (Maya) or the **N-panel** (Blender). It can stay open while you work, and your choices travel with each copy.

![The Settings panel in 3ds Max, Maya and Blender](store/copypaste9000/manual/panels.png)

### Copy from
- **Selected**: only the selected objects.
- **Visible**: everything visible (used when nothing is selected).

### Include
- **Smoothing Groups**: hard and soft edges. Keep it on.
- **Tangents and Binormals**: for normal-mapped assets.
- **Subdivision** (Subdivision Modifiers in Max): sends the cage, not the dense mesh, and rebuilds the subdivision on the other side. Off, the smoothed mesh is what arrives.
- **Textures**: packs the textures into the copy.
- **Animation**: bakes keyframes.
- **Cameras / Lights**: brings them along.

### Mode
- **Nothing ticked (FBX)**: low-poly, game assets, subdivision cages. All UV sets and materials.
- **Auto Voxel Detection (FBX + OBJ)**: for mixed scenes. Dense or remeshed meshes go one way, cages the other, automatically.
- **Sculpt / Voxels (OBJ)**: high-poly sculpts and voxel meshes. A fast snapshot of what you see, even with millions of polygons. The Include boxes don't apply here.
- **3ds Max Compatible** (Max only): a native Max scene that carries everything, for Max to Max.

---

## 4. Live subdivision

Tick **Subdivision** and the base cage travels with a little recipe. On paste it becomes:

- **3ds Max**: TurboSmooth (or OpenSubdiv for crease-only models), at the same iterations.
- **Maya**: Smooth Mesh Preview, with hard edges kept.
- **Blender**: a Subdivision Surface modifier.

Edge creases come along too.

![TurboSmooth in Max becomes Smooth Mesh Preview in Maya and a Subdivision modifier in Blender](store/copypaste9000/manual/subdivision.png)

---

## 5. What survives the trip

- **Geometry**: quads and polygons with 5 or more sides kept (FBX). OBJ mode triangulates.
- **Hard edges**: exactly as modelled.
- **UVs**: every UV set (FBX). OBJ mode keeps the first.
- **Materials**: reused by name, no duplicates. Wood and Wood1 stay two materials.
- **Colours**: a Max blue looks the same blue in Maya and Blender.
- **Names**: clean names on the other side, accents included.
- **Scale**: different unit setups paste at the right real-world size.
- **Reference images** (Blender image empties): paste as a plane with the picture on it.

---

## 6. Tips

- **Name clash?** If the scene already has an object with that name, you choose: replace the old one, or keep both and give the pasted one a number. Replace only deletes the old object once the new one has arrived.
- **Heavy sculpt?** Switch to **Sculpt / Voxels** for a much faster copy.
- **Mixed scene?** **Auto Voxel Detection** sorts it for you.
- The clipboard always holds the last thing you copied, so you can paste it into several apps.

---

## 7. FAQ and troubleshooting

**Nothing happens on Paste.**
Copy something first, in any app. The clipboard lives in `%LOCALAPPDATA%\CopyPaste9000\`.

**Max: I can't find the buttons.**
Customize > Customize User Interface > category **9000 Toolkit**. Drag **CP9: Copy** and **CP9: Paste** where you like them.

**Blender: no panel.**
Enable **CopyPaste9000** in Preferences > Add-ons, then press **N** in the 3D view.

**Maya: no shelf.**
Restart Maya once after installing. The shelf is called **Toolkit9000**.

**My subdivision arrived collapsed.**
Tick **Subdivision** in the Settings panel before you copy, in the app you copy from.

**PowerShell won't run the installer.**
Right-click install.ps1 > Properties > tick **Unblock**, then try again.

---

## 8. Support

Something weird on the other side? Message me through Gumroad with the two apps and their versions, and I'll help.

Copy. Paste. Done. 🟧
