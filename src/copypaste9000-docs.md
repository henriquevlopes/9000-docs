# Copy Paste 9000 — User Manual

*Version 2.0.13 · 3ds Max 2024+ · Maya 2022+ · Blender 4.2+*

Hello, operator. Copy Paste 9000 is a clipboard between 3ds Max, Maya and Blender. Select, **Copy**, switch app, **Paste**. Shape, hard edges, live subdivision, UVs, materials and names arrive as you built them. No FBX export dialogs, no smoothing group clean-up.

Works in every direction: Max ↔ Maya ↔ Blender, and Max to Max too.

---

## 1. Install (one script, all apps)

1. Unzip the download.
2. Right-click **install.ps1** > **Run with PowerShell**. It finds every installed version of Max, Maya and Blender.
3. Restart each app once.

Then, per app:

- **3ds Max**: go to **Customize > Customize User Interface**, category **9000 Toolkit**. Drag **CP9: Copy**, **CP9: Paste** and **CP9: Menu** onto a toolbar, quad menu or hotkey.
- **Maya**: a **9000 Toolkit** menu appears, with hotkeys **Ctrl+Shift+C** (copy) and **Ctrl+Shift+V** (paste).
- **Blender**: Edit > Preferences > Add-ons, enable **CopyPaste9000**. It lives in the sidebar (N) under the **CopyPaste9000** tab.

To uninstall: right-click **uninstall.ps1** > **Run with PowerShell**.

---

## 2. Quick start

1. In app A, select your objects.
2. **Copy** (CP9: Copy / Ctrl+Shift+C / the Copy button).
3. Switch to app B.
4. **Paste**.

Paste has no options. It reads what you copied last and does the right thing.

---

## 3. The Settings panel

Open it with **CP9: Menu** (Max), the **9000 Toolkit** menu (Maya) or the **N-panel** (Blender). It can stay open while you work, and your choices travel with each copy.

### Copy from
- **Selected**: only the selected objects.
- **Visible**: everything visible (used when nothing is selected).

### Include
- **Smoothing Groups**: hard and soft edges. Keep it on.
- **Tangents and Binormals**: for normal-mapped assets.
- **Subdivision**: sends the cage, not the dense mesh, and rebuilds the subdivision on the other side.
- **Textures**: packs the textures into the copy.
- **Animation**: bakes keyframes.
- **Cameras / Lights**: brings them along.

### Mode
- **Default (FBX)**: low-poly, game assets, subdivision cages. All UV sets and materials.
- **Auto Voxel Detection (FBX + OBJ)**: for mixed scenes. Dense or remeshed meshes go one way, cages the other, automatically.
- **Sculpt / Voxels (OBJ)**: high-poly sculpts and voxel meshes. A fast snapshot of what you see, even with millions of polygons.

---

## 4. Live subdivision

Tick **Subdivision** and the base cage travels with a little recipe. On paste it becomes:

- **3ds Max**: TurboSmooth (or OpenSubdiv for crease-only models), at the same iterations.
- **Maya**: Smooth Mesh Preview, with hard edges kept.
- **Blender**: a Subdivision Surface modifier.

Edge creases come along too.

---

## 5. What survives the trip

- **Geometry**: quads and n-gons kept (FBX). OBJ mode triangulates.
- **Hard edges**: exactly as modelled.
- **UVs**: every UV set (FBX). OBJ mode keeps the first.
- **Materials**: reused by name, no duplicates.
- **Names**: clean names on the other side.
- **Scale**: different unit setups paste at the right real-world size.
- **Reference images** (Blender image empties): paste as a plane with the picture on it.

---

## 6. Tips

- **Name clash in Maya?** A dialog asks: **Replace existing**, **Rename pasted** or **Cancel**.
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

**My subdivision arrived collapsed.**
Tick **Subdivision** in the Settings panel before you copy.

**PowerShell won't run the installer.**
Right-click install.ps1 > Properties > tick **Unblock**, then try again.

---

## 8. Support

Something weird on the other side? Message me through Gumroad with the two apps and their versions, and I'll help.

Copy. Paste. Done. 🟧
