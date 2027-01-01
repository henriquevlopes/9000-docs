# BakeFix 9000 — User Manual

*Version 1.5.0 · Adobe Substance 3D Painter 12.2 · Windows*

Welcome, operator. BakeFix 9000 gives Painter three tools for the bad spots in your baked mesh maps: **Content-Aware**, **Clone** and **Healing**. Paint on the model, see the repair, click **Merge**. Every generator, smart mask and smart material that reads those maps follows. A fourth tool, **Move Apart**, keeps parts from darkening each other in the first place.

![Painting out two bad spots with Content-Aware](store/bakefix9000/content-aware.gif)

---

## 1. Install (about 30 seconds)

1. Close Painter.
2. Unzip and copy the **BakeFix9000** folder into `Documents\Adobe\Adobe Substance 3D Painter\python\plugins\`
3. Start Painter. The tools are in the **9000** toolbar.

**No buttons?** Open the **Python** menu and tick **BakeFix9000**.

**Gone after baking?** You have version 1.4.5. Painter 12.2 hides the toolbar in Baking mode and doesn't bring it back. Version 1.4.6 fixes that, and the old bake no longer flashes after a **Clone** stroke. Download it again from your Gumroad library and copy the new folder over the old one.

---

## 2. Quick start: fix a bad spot

1. Click a tool. The brush is ready.
2. Paint over the bad spot, in the 3D or the 2D view. The repair shows when you let go of the mouse.
3. Click **Merge**, over the view at the right, and confirm. The repairs go in the mesh maps and your layer stack is as it was.

---

## 3. Which tool?

- **Content-Aware**: rebuilds the spot from what is around it. Just paint. Good for smudges, stray shadows and screws you want gone.
- **Clone**: copies a good spot exactly as it is. Alt+click the good one, then paint over the bad one.
- **Healing**: copies the detail of a good spot and keeps the tone of the place you paint. Alt+click the good one, then paint.

Switch tools whenever you like. What you paint last goes on top. The source moves along with the brush, as in Photoshop.

Alt+drag still turns the camera. After turning, Alt+click the good spot again, or the copy comes from somewhere else.

Leave some good map around the area, because that is where the detail comes from. To erase a screw, paint a bit wider than the screw, so the soft shadow around it in the AO goes too.

One Ctrl+Z takes back one stroke. Painter's own symmetry works too.

---

## 4. Merge now, later or never

**Merge** and the arrow next to it are there while one of the three tools is on.

Click the tool again, or pick any other tool, and it is off. Your repairs wait in a **BakeFix** folder on top of your layers, and Normal and AO keep showing on the model. Save, close, come back another day, click a tool and go on.

Generators only see the repairs after **Merge**, because they read the mesh maps.

While repairs wait, the mixing of AO and Normal in Texture Set Settings is **Replace**. Yours comes back after **Merge**.

---

## 5. The arrow next to Merge

- **The maps**: untick the ones to leave alone. Untick one that is already repaired and its original bake comes back. Tick it again for the repaired one.
- **Compare**: shows the original bakes and puts the tool away. Click any of the three tools to see the repaired ones.
- **Restore**: puts all the original bakes back and forgets the repairs, also the ones you have not merged yet.

---

## 6. Move Apart: bake parts on their own

Parts that sit close together darken each other in the AO. **Move Apart** moves them away for the bake, high and low poly together, and back after it. The bake is Painter's own, with your settings.

![Dragging parts away, baking, and putting them back](store/bakefix9000/move-apart.gif)

1. Save your project.
2. Click **Move Apart** in the **9000** toolbar. Painter's brush is off while this tool is on.
3. Click a part in the 3D view. **Ctrl+click** adds or removes one. Parts that are hard to reach are in the list under the arrow next to **Put Back**.
4. Drag one of the three arrows as far as you like, then click **Move**, over the view.
5. Bake **Normal** and **AO** as you always do.
6. Click **Put Back**. Everything is where it was.

**Esc** during a drag cancels it. **Esc** again puts the tool away.

- **Names have to match**, as for Painter's **By Mesh Name**: `knife_low` and `knife_high`. The suffixes come from your bake settings.
- The meshes have to be **binary FBX** or **OBJ**, and still on your disk where the project found them.
- Bake **Curvature**, **Thickness** and **Position** with the parts in place. They change on every part while something is apart.
- Strokes you painted in the 3D view seem to slip off a part that is away and land on what is behind it. They are back on it after **Put Back**.
- The first time Painter reloads a mesh, it draws your strokes again and a few pixels can come out slightly different. Painter does that without this tool too.
- Parts you move together still darken each other if they stay close. Move them apart from each other too.

---

## 7. Baking again

A new bake is never changed behind your back. It becomes the new original. Bad spots again? Paint and **Merge** once more.

---

## 8. Good to know

- To see a map while you repair it, pick its view (Ambient Occlusion, Curvature...). The view goes back when you put the tool away.
- With maps larger than 2K, the repair you see while painting is half size, so it shows sooner. **Merge** always works in full size.
- UDIM projects: every UV tile gets the repair. The more tiles, the longer until you see it.
- UV seams: the other side of a seam is matched on AO, Curvature, Thickness and World Space Normal when a **Position** map is baked. Tangent-space Normal and ID maps are rebuilt per UV island.
- I haven't tested real bakes of Thickness and World Space Normal yet.
- Position maps get a smooth fill, never copied detail.
- Bent Normals, Height and Opacity maps are not in the list, because Painter can't export them.
- Repairs that wait use a spare User channel of the Texture Set, and one more each for **Clone** and **Healing** (two each with UV tiles). They are gone after **Merge**.

---

## 9. Your project file

Your project saves the repaired maps and the original bakes. Painter keeps the older ones too, so a 4K map can add around 18 MB each time you merge.

**File > Remove unused resources...** gets that space back, but it also deletes the original bakes. **Compare** and **Restore** can't bring them back after that.

---

## 10. FAQ

**Does it replace a good bake?**
No. If half the model baked badly, fix the cage first. BakeFix is for the few spots that still won't behave.

**Where did Merge go?**
It is only there while Content-Aware, Clone or Healing is on. Click one of them.

**Can I take a Merge back?**
Yes. Ctrl+Z takes it back and your repairs wait again. **Restore** brings all the original bakes back.

**Does it work on macOS or Linux?**
No, it is Windows only. I tested it with Painter 12.2.

---

## 11. Uninstall and help

Delete the **BakeFix9000** folder from the plugins folder. Maps you already merged stay in your projects.

Something went wrong? It says so in Painter's log, in red. Send me that line on Gumroad and I'll help.
