# HiPoly9000 — User Manual

*3ds Max 1.9 (Max 2024–2027) · Maya 1.5 (Maya 2026, Windows)*

Greetings, operator. HiPoly9000 turns a blockout, a Boolean mess or a kitbash into one clean, dense, smooth high-poly surface. Ready to bake. One button: **CHONK IT**. No sculpting pass, no round-trip to another app.

Jump to: **3ds Max** (sections 1–6) · **Maya** (sections 7–10) · **FAQ** (11)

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
4. That's it. **Live** is on (the button is blue), so the high-poly is already there and follows every change you make.
5. Click **Panel** for one window with everything in it: your objects, their settings and all their Booleans. See section 6.

Want to decide yourself when it builds? Click **Live** to switch it off, and **CHONK IT** shows up next to it. Press that. Press it again after a tweak: if nothing big changed, it reuses the last build, so small tweaks are fast.

## 3. Live: the high-poly follows while you model

With **Live** on, the final mesh updates while you work. Not a preview: the same dense mesh you bake.

- **Move, add or switch off a Boolean** below HiPoly9000 and the high-poly follows the mouse. Let go and the last bit of detail is filled in.
- **Each Boolean can have its own edge.** Pick it in the panel (section 6), or open the Boolean modifier and pick the operand: the same rows are there. **Smoothing** (lower = sharper than the rest), **Edge**, and its **Size** and **Depth**. **Sharps** has to be on Booleans.
- **The edges:** **Round** is a soft edge, **Chamfer** a flat one, **Panel** a step round the cut, **Groove** a channel round it. **PanelCut** opens no hole at all: the surface stays level and gets a thin gap all round the Boolean, like a hatch or a car door. **Size** is how thick the gap is, **Depth** how deep, and **Profile** picks V, U or square. Want it tight with soft edges? Set **Size** to how wide the gap should be, then raise that Boolean's **Smoothing** to round its edges. The gap below stays as narrow and as deep as you set it. A Boolean's Smoothing never counts above the object's own.
- **Wireframe** shows the edges of the high-poly when the viewport shows Edged Faces.
- **Decimate to** works too. It runs once nothing moves.

- **Weld Parts** works here too. Ticked, parts that touch melt together. Unticked, they stay separate. A Subtract, Split or PanelCut goes through every part, and a Union joins the parts it touches.

While Live is on, Auto Update and Save in Scene are grey, because Live does that by itself. Your settings are kept for when you turn it off. Scenes you saved with Live on in 1.6 to 1.8 open with Weld Parts ticked, so they look the same. Scenes from before 1.6 open with Live off and look the same as always.

**Turning Live off?** The Booleans that Live kept sharper than the body get ticked in Sharp Details for you, so CHONK IT keeps them crisp too. That only happens while nothing is ticked there yet. Chamfer, Panel, Groove and PanelCut need Live: CHONK IT makes plain crisp cuts of them.

**Several materials on one object?** With a Material modifier on a selection above HiPoly9000, the object shows one colour while you drag. The right colours come back after you let go: at once on a light model, a few seconds on one with a million faces.

**What needs CHONK IT:** Smoothing above 5, Sharps on Materials and Thickness. The line under the button tells you when that happens, and CHONK IT shows up next to Live.

**What your PC needs:** a graphics card with DirectX 11 and at least 1.5 GB of memory. For heavy models I'd go for 8 GB on the card and 32 GB of RAM. Without a suitable card the processor does the work: same mesh, slower. I tested Live in 3ds Max 2024 only. It's included for 2025 to 2027, so tell me if something acts up there.

## 4. The settings

**Live** sits on top, with **CHONK IT** next to it when Live is off or can't run. The line under them shows the last build time, **Settings changed** when the mesh is out of date, or why a build failed. Hover over it to read a long message in full.

- **Resolution**: the one dial for detail. Smaller = finer, heavier, slower.
- **Smoothing**: how many smoothing passes. More = rounder.
- **Sharps** (Off / Booleans / Materials): what stays crisp. See section 5.
- **Decimate to**: tick it and set the percent of triangles to keep. A much lighter mesh that looks the same, in a fraction of ProOptimizer's time. Changing only the percent updates almost instantly.
- **Weld Parts**: melts separate pieces into one watertight surface. Off (the default) keeps them apart and builds faster. Works with Live on or off.
- **Auto Update**: rebuilds when you change a setting. Never on its own.
- **Fix Scale**: appears when the object is scaled unevenly or mirrored. One click moves the scale into an XForm, so the result isn't stretched. Undo works.
- **Save in Scene**: keeps the built result in the file for an instant reopen. Off by default, so scenes stay small.
- **Advanced**: Smooth Style (Soft / Fast), Smooth Radius (how far each pass reaches) and Thickness (grow or shrink the whole result).

## 5. Sharp Details: soft body, crisp cuts

This is for CHONK IT, with Live off. With Live on, set each Boolean in its own panel (section 3).

**With Booleans**

1. Stack it like this: **HiPoly9000 > Boolean > HiPoly9000**.
2. In the top HiPoly9000, set **Sharps** to **Booleans**.
3. In the **Sharp Details** rollout, tick the cutters you want crisp.

Move a cutter, rebuild, and the sharp edge follows.

**With Materials (no Boolean needed)**
Give each side of an edge its own material and set **Sharps** to **Materials**. Every corner where two materials meet stays crisp.

In the Sharp Details rollout: **Detail** (higher = crisper and slower), **Rounding** (Off to Max), and **Reach** and **Blend** for how the cuts meet the body, with a live preview while you drag.

## 6. The panel: everything in one window

Click **Panel** at the bottom of the modifier. Now you don't have to jump between HiPoly9000 and the Boolean modifiers any more. It changes the same modifiers you see in the stack, so use whichever you like.

You can also put it on a toolbar or a key: **HiPoly9000** is in the **9000 Toolkit** category under Customize User Interface.

**Objects**

- Every object with HiPoly9000 is in the list, with its **final triangle count** (after Decimate). Modifiers you put above HiPoly9000 aren't counted.
- The list is as high as what's in it, up to 15 rows, and then it scrolls. Drag the handle under it to set another limit, double-click the handle to go back to 15. The Booleans list does the same.
- Click a row to work on that object. The tick switches its HiPoly9000 on and off.
- Pick several rows and a setting goes to all of them, in one undo step. A blank value means they differ.
- **Add** puts HiPoly9000 on whatever you have selected. One object starts with Live on. Several at once start with it off, so fifty objects don't fill your graphics card.
- **Bake** turns the result into a plain mesh and keeps the original hidden. **Restore** brings the original back.

**Booleans**

1. Click **Union**, **Subtract**, **Intersect** or **Split**.
2. Click the object in the viewport. Done, it's in the list.

From there:

- Click a row to pick that piece, ready to move.
- **Show: Outline** draws only the outline of the picked piece, so you can see what it does to the mesh. **Wireframe** shows all its edges, like before.
- The tick switches a piece on and off, and the bin takes it out.
- Already have pieces selected in the scene? **Add Selected** adds them all.

**Use one shape in several objects: Live Reference**

- Turn on **Live Reference** under the list before you add a shape. The shape then stays in the scene, so you can add the same one to other objects too. Move it and every object that uses it follows. A small sign in the list shows which Booleans are live references.
- **It moves with its object.** The first object that uses the shape takes it along when you move it. Does another one use it as well? Pick the shape in that object's list and tick **Moves with**.
- Max hides a live reference in the viewport. While you're picking shapes in the panel it shows see-through, so you can click it.
- The switch only counts for shapes you add from then on.

**Link them: parents and children**

- **Drag a Boolean onto another one** and it becomes its child. Move, turn or scale the parent and its children go along.
- **Drag between two rows** to change the order. **Drag below the list** to unlink.
- The small arrow folds a branch. The **Left** and **Right** keys do it too.
- Linking never changes the order of the Booleans or the result, only what moves together.
- Take a parent out and its children stay where they are, unlinked.
- A Boolean that is still an object in the scene can only be linked to another object in the scene.

**Edge**

With a piece picked, its own section shows **Round**, **Chamfer**, **Panel**, **Groove** and **PanelCut**, with **Smoothing**, **Size** and **Depth**. Edges need Live.

**A material for each Boolean: Material ID**

1. Put a **Multi/Sub-Object** material on the object.
2. Pick a Boolean and set its **Material ID**, next to Smoothing. 1 is the body.

What that Boolean makes gets the material with that ID: the walls and floor of a Subtract, the shape a Union adds, the whole part inside a Split, or the inside of a PanelCut. The line between two materials is a clean edge in the mesh, also after Decimate. On a PanelCut it runs along the bottom of the gap, so each side keeps its own wall. It needs Live.

**Advanced** has the settings you touch less: Sharps, Weld Parts, Auto Update, Save in Scene and Fix Scale.

**Where did HiPoly Manager 9000 go?** The panel does its job now. If you had its button on a toolbar, that button opens the panel.

**Bonus: clean OBJ bakes.** Max writes the smooth normals of rotated objects the wrong way in OBJ files. With HiPoly9000 installed, they're fixed in the file right after export. No Reset XForm, keep your modifiers.

---

## Maya

## 7. Install (about 10 seconds)

1. Unzip and start Maya 2026.
2. Drag **drag_into_maya.py** into the viewport.
3. A **HiPoly9000** shelf tab appears. No restart.

To update or uninstall, drag the same file in again and choose **Update** or **Uninstall**.

**No shelf tab?** Windows > Settings/Preferences > Plug-in Manager, tick **Loaded** and **Auto load** next to HiPoly9000.mll.

## 8. Quick start

1. Select your mesh.
2. Click the button on the **HiPoly9000** shelf. The HiPoly9000 window opens.
3. Click **CHONK IT**.

The original stays hidden underneath. HiPoly sits in the construction history, so you can keep editing the blockout and the high-poly follows.

The line at the top of the window tells you where you are: green **HiPoly is on…**, grey **No HiPoly on… yet**, or **Baked**. Hover over any setting for a longer explanation.

## 9. The settings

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

## 10. Sharp Details in Maya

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

## 11. FAQ and troubleshooting

**Does it keep my UVs or material IDs?**
No. The surface is rebuilt from scratch, so the high-poly has no UVs. For baking you only need UVs on the low-poly. (Maya keeps your shading groups. In 3ds Max a Boolean can have its own Material ID, see section 6.)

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

## 12. Support

Something acting weird? Message me through Gumroad and I'll sort it out. Please include your Max or Maya version. For Max, the log helps a lot:

`%LOCALAPPDATA%\Autodesk\3dsMax\<version> - 64bit\ENU\Network\Max.log` (search for "HiPoly9000")

Now go CHONK something. 🟧
