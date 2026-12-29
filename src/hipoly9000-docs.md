# HiPoly9000 — User Manual

*3ds Max 1.6 (Max 2024–2027) · Maya 1.5 (Maya 2026, Windows)*

Greetings, operator. HiPoly9000 turns a blockout, a Boolean mess or a kitbash into one clean, dense, smooth high-poly surface. Ready to bake. One button: **CHONK IT**. No sculpting pass, no round-trip to another app.

Jump to: **3ds Max** (sections 1–5) · **Maya** (sections 6–9) · **FAQ** (10)

---

## 3ds Max

## 1. Install (about 30 seconds)

1. Close 3ds Max completely.
2. Unzip the download anywhere.
3. Double-click **install.bat**.
4. Pick **[I] Install**, then your Max version (or **[A]** for all of them).
5. Start Max. **HiPoly9000** is in the Modifier List under **9000 Toolkit**.

No admin rights needed. To uninstall, run install.bat again and pick **[U] Uninstall**.

**Windows blocked the files?** Right-click install.ps1 > Properties > tick **Unblock** > OK. Same for install.bat if needed.

## 2. Quick start

1. Select a mesh.
2. Add the **HiPoly9000** modifier.
3. Set **Resolution**: smaller = more detail, more polygons. The first value comes from the size of your object, and a grid shows the size while you adjust it.
4. Press **CHONK IT**.

That's it. Tweak a setting and press CHONK IT again: if nothing big changed, it reuses the last build, so small tweaks are fast.

## 3. The settings

**CHONK IT** sits on top. The line under it shows the last build time, **Settings changed** when the mesh is out of date, or why a build failed. Hover over it to read a long message in full.

- **Resolution**: the one dial for detail. Smaller = finer, heavier, slower.
- **Smoothing**: how many smoothing passes. More = rounder.
- **Sharps** (Off / Booleans / Materials): what stays crisp. See section 4.
- **Decimate to**: tick it and set the percent of triangles to keep. A much lighter mesh that looks the same, in a fraction of ProOptimizer's time. Changing only the percent updates almost instantly.
- **Weld Parts**: melts separate pieces into one watertight surface. Off (the default) keeps them apart and builds faster.
- **Auto Update**: rebuilds when you change a setting. Never on its own.
- **Fix Scale**: appears when the object is scaled unevenly or mirrored. One click moves the scale into an XForm, so the result isn't stretched. Undo works.
- **Save in Scene**: keeps the built result in the file for an instant reopen. Off by default, so scenes stay small.
- **Advanced**: Smooth Style (Soft / Fast), Smooth Radius (how far each pass reaches) and Thickness (grow or shrink the whole result).

## 4. Sharp Details: soft body, crisp cuts

**With Booleans**

1. Stack it like this: **HiPoly9000 > Boolean > HiPoly9000**.
2. In the top HiPoly9000, set **Sharps** to **Booleans**.
3. In the **Sharp Details** rollout, tick the cutters you want crisp.

Move a cutter, rebuild, and the sharp edge follows.

**With Materials (no Boolean needed)**
Give each side of an edge its own material and set **Sharps** to **Materials**. Every corner where two materials meet stays crisp.

In the Sharp Details rollout: **Detail** (higher = crisper and slower), **Rounding** (Off to Max), and **Reach** and **Blend** for how the cuts meet the body, with a live preview while you drag.

## 5. HiPoly Manager 9000

Click **Manager** at the bottom of the modifier. You see every HiPoly9000 object in one list, and can **Build**, **Bake**, **Restore**, set **Auto Update**, **Decimate** and **Resolution** for many objects at once. Double click a value to change it, or **State** and **Auto** to switch them. Ctrl+Z works.

Adding the modifier to several selected objects also works: CHONK IT gives each one its own modifier and its own mesh.

**Bonus: clean OBJ bakes.** Max writes the smooth normals of rotated objects the wrong way in OBJ files. With HiPoly9000 installed, they're fixed in the file right after export. No Reset XForm, keep your modifiers.

---

## Maya

## 6. Install (about 10 seconds)

1. Unzip and start Maya 2026.
2. Drag **drag_into_maya.py** into the viewport.
3. A **HiPoly9000** shelf tab appears. No restart.

To update or uninstall, drag the same file in again and choose **Update** or **Uninstall**.

**No shelf tab?** Windows > Settings/Preferences > Plug-in Manager, tick **Loaded** and **Auto load** next to HiPoly9000.mll.

## 7. Quick start

1. Select your mesh.
2. Click the button on the **HiPoly9000** shelf. The HiPoly9000 window opens.
3. Click **CHONK IT**.

The original stays hidden underneath. HiPoly sits in the construction history, so you can keep editing the blockout and the high-poly follows.

The line at the top of the window tells you where you are: green **HiPoly is on…**, grey **No HiPoly on… yet**, or **Baked**. Hover over any setting for a longer explanation.

## 8. The settings

**Remesh**

- **Resolution**: the smallest detail kept. Smaller = more detail, more triangles. **Auto** picks a size from the object.
- **Smoothing**: how round the surface gets. 0 stays blocky.
- **Smooth Style**: Gaussian (soft) or Mean (firmer).

**Decimate**

- **Decimate to %**: 100 keeps everything, 50 keeps about half. Flat areas lose triangles first.
- **Smooth Normals**: soft shading on the result. Switch off on huge meshes for speed.

**Buttons**

- **Bake**: the result becomes the object's own mesh. A hidden backup of the original goes into **HiPoly9000_backups**.
- **Revert Bake**: brings the original back from that backup. Tick **Re-apply settings** to get HiPoly back too.
- **Remove**: takes HiPoly off. The mesh looks exactly as before.

The same settings are in the Attribute Editor (Ctrl+A) and the Channel Box.

## 9. Sharp Details in Maya

**With Booleans**

1. Select two overlapping meshes and use **Mesh > Booleans > Difference** (Union and Intersection work too).
2. **Don't delete history** after the Boolean. HiPoly reads it.
3. Select the result and click **CHONK IT**.
4. In **Sharp Details**, set **Sharps** to **Booleans**.

Move a cutter in the Outliner and the cut and the remesh update.

**With Material Borders**
Assign a different material to the faces on each side of an edge, *before* CHONK IT. Then set **Sharps** to **Material Borders**.

**Detail**, **Rounding**, **Reach** and **Blend** tune the cuts in both modes.

---

## 10. FAQ and troubleshooting

**Does it keep my UVs or material IDs?**
No. The surface is rebuilt from scratch, so the high-poly has no UVs. For baking you only need UVs on the low-poly. (Maya keeps your shading groups.)

**Is it a retopology tool?**
No. It makes a dense mesh for baking, printing and high-poly export, not clean quads for rigging.

**A build is taking forever.**
Hold **Esc** for a moment. The build stops and the previous result stays. Use a bigger Resolution and build again.

**Max: the modifier isn't in the list.**
Run install.bat again, check it shows **[x] INSTALLED** for your Max version, and that you started that same version.

**Max: "Install failed / Access denied".**
Close every 3ds Max window first. Windows locks the plugin while Max runs.

**Maya: "No Boolean in this object's history".**
The history was deleted after the Boolean. Undo back, or make the Boolean again.

**Maya 2024 or 2025?**
Not supported yet. Maya 2026 only, for now.

---

## 11. Support

Something acting weird? Message me through Gumroad and I'll sort it out. Please include your Max or Maya version. For Max, the log helps a lot:

`%LOCALAPPDATA%\Autodesk\3dsMax\<version> - 64bit\ENU\Network\Max.log` (search for "HiPoly9000")

Now go CHONK something. 🟧
