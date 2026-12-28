# Aligner 9000 — User Manual

*Version 1.1.0 · Blender 4.5 or newer*

Hey operator. Aligner 9000 is one menu for lining things up: vertices, objects and UVs. It also has Set Origin, which puts the origin where you want it, and Workplane, which lets you work on a sloped face as if it were the floor.

---

## 1. Install (about 30 seconds)

1. In Blender, open **Edit > Preferences > Get Extensions**.
2. Click the small arrow in the top right corner and choose **Install from Disk**.
3. Pick the zip. Don't unzip it.

**Check it worked:** press **Shift Ctrl D** in the 3D view. The Align menu opens.

---

## 2. The menu

![The Align menu in Object Mode and in Edit Mode](store/aligner9000/manual/menu.png)

**Shift Ctrl D** opens it in Object Mode, Edit Mode and the UV Editor. The align buttons are also in the sidebar (**N**), on the **Align** tab. **Set Origin** and **Workplane** are in the bottom right of the menu, and next to Snap at the top of the 3D view. You can change the shortcut in the add-on's preferences.

---

## 3. Align and space

![Vertices going to the same height with one click on Top](store/aligner9000/blender/vertices.gif)

- **Left, Right, Top, Bottom**: everything goes onto the one furthest that way on screen.
- **Middle, Zero, Cursor**: onto the middle of the selection, onto 0, or onto the 3D cursor, on the axis you click. Zero X closes the gap in the middle of a mirrored model.
- **Space**: equal gaps between three or more objects, or UV islands. The two at the ends stay.

![A messy row of cubes lined up, then spaced evenly](store/aligner9000/blender/objects.gif)

Objects line up by their origins. Hold **Alt** when you click to use the active object's axes, or **Ctrl** for the 3D cursor's axes.

---

## 4. Set Origin

![The origin placed on a door's hinge, then the door swinging open](store/aligner9000/blender/hinge.gif)

Moves the origin and leaves the model where it is. You'll find it in the menu, at the top of the 3D view, and in Blender's own **Object > Set Origin** and right-click menus.

- **Click to Place**: click on the model where the origin should go. Click again to correct it, **Enter** to confirm, **Esc** to cancel. Hold **Ctrl** to snap to corners, or **Shift** to turn the origin to face the way the surface does.
- **Top, Center, Base**: of everything you selected. Hold **Alt** and each object gets its own.
- **Selected**: the middle of the vertices, edges or faces you picked in Edit Mode.
- **World**: the zero of the scene. It's in the Set Origin menu at the top of the 3D view.

![The origin going to the back edge of a chest lid, then the lid opening](store/aligner9000/blender/lid.gif)

To put a row of things on the floor, click **Base** with **Alt** held, then **Zero Z**.

![Five crates getting their origin at the base and dropping to the floor](store/aligner9000/blender/floor.gif)

---

## 5. Workplane

![A crate sliding up a ramp along the workplane](store/aligner9000/blender/slide.gif)

Select a face in Edit Mode and click **Workplane**. Move, rotate and scale now follow that face: **G Y** slides along it, **G Z** lifts straight off it. Click it again and everything goes back to how it was.

The small arrow next to the button at the top of the 3D view has two options:

- **Cursor and Pivot Follow**: the 3D cursor and the pivot go to the face too. On by default.
- **New Meshes Stand on It**: what you add with **Shift A** stands on the face, already turned to match.

![A cylinder added standing on a sloped roof](store/aligner9000/blender/stand.gif)

---

## 6. Onto Face

![A chimney landing on a sloped roof](store/aligner9000/blender/onto.gif)

Select vertices in Edit Mode, click **Onto Face** and point at a face. It can be on another object. Dots show where the vertices will land. Click to do it.

- **E**: along their own edges.
- **X / Y / Z**: along that axis. Same key again for the shortest way.
- **Esc or right-click**: cancel.

---

## 7. Flatten

![Bumpy faces going flat on each side of a sharp edge](store/aligner9000/blender/sharp.gif)

A row of edges goes straight between its two ends. Faces, a loop or loose vertices go flat.

- **B**: pick points and edges to lock. They stay, and the rest works around them. **B** again when done.
- **S**: each group of faces between sharp edges gets its own plane.
- **E**: space the vertices of a row evenly.
- **Click or Enter**: confirm. **Esc or right-click**: cancel.

![A crooked row of edges going straight and evenly spaced](store/aligner9000/blender/edges.gif)

---

## 8. 3 Point Align

![One object snapping onto another after six clicks](store/aligner9000/blender/three.gif)

In Object Mode, click three points on the object you want to move, then three on the object it goes to, in the same order. Clicks snap to the corners of the face, or to whatever is picked in Blender's snapping menu. Hold **Ctrl** to click anywhere.

**Backspace** takes back the last point. When it's done, the box in the bottom left has **Flip** (the other side) and **Match Size**.

---

## 9. Nudge

![A block moving one step at each tap of an arrow key](store/aligner9000/blender/nudge.gif)

Click a step, then use the **arrow keys** or **W A S D**. Up is up on your screen, along the closest axis.

- **1 to 4**: change step.
- **+ / -**: double or halve it.
- **Enter, Esc or a click**: done. Nudges you made stay.

Set your own four steps in the add-on's preferences.

---

## 10. FAQ and troubleshooting

**Shift Ctrl D does something else.**
Another add-on uses it. Pick a new shortcut in Aligner 9000's preferences, or use the sidebar.

**Onto Face says "That way runs along the face".**
The direction you picked never reaches that face. Press the key again for the shortest way.

**Which systems did you test?**
I tested it in Blender 4.5, 5.2 and 5.3 on Linux. It has no system-specific parts, so Windows and macOS should work the same.

---

## 11. Support

Something acting weird? Message me through the store where you got it.
