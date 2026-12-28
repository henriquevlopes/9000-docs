# Edge Constraint 9000 — User Manual

*Version 1.0.0 · Blender 4.5 or newer*

Hey operator. Edge Constraint 9000 makes Move, Rotate and Scale follow the surface you already have. The loop goes where you drag it, and the shape stays put.

---

## 1. Install (about 30 seconds)

1. In Blender, open **Edit > Preferences > Get Extensions**.
2. Click the small arrow in the top right corner and choose **Install from Disk**.
3. Pick the zip. Don't unzip it.

**Check it worked:** go into Edit Mode and press **N**. The sidebar has an **Edge Constraint** tab.

---

## 2. Turn it on

![The Edge Constraint tab in the sidebar](store/edgeconstraint9000/manual/panel.png)

Click **Edge Constraint** in the sidebar, or use the entry at the bottom of the **Edge** menu. While it's on, **G**, **R** and **S** slide your selection along its edges. Click again and Blender's own tools are back.

**Want a shortcut?** None is set, so nothing of yours gets overwritten. Right-click the button and choose **Assign Shortcut**, or set it in the add-on's preferences.

---

## 3. Move a loop

![The same loop moved with Blender's Move and with Edge Constraint](store/edgeconstraint9000/manual/move.gif)

Select the loop, press **G** and drag. Each vertex slides along the edges it's connected to. Press **X**, **Y** or **Z** to keep to one axis, and the same key again to free it. **Shift** plus the axis key keeps to a plane.

---

## 4. Tilt a loop

![The same loop turned with Blender's Rotate and with Edge Constraint](store/edgeconstraint9000/manual/tilt.gif)

Press **R** and turn it. The angle shows next to the mouse. **X**, **Y** and **Z** pick the axis.

---

## 5. Flatten a loop

![A wobbly loop going flat](store/edgeconstraint9000/manual/flat.gif)

Press **S**, then **Z**, then **0**, and confirm. The loop goes level. Use **X** or **Y** to flatten it the other way.

---

## 6. Keys while dragging

- **X / Y / Z**: lock to an axis. Same key again to free it.
- **Shift + X / Y / Z**: move on a plane.
- **Ctrl** (Cmd on a Mac): snap.
- **Shift**: slow down, for small moves.
- **U**: Ignore Selected Edges on or off (move and scale).
- **0 to 9**: type a scale factor.
- **Esc or right-click**: cancel, everything goes back.

---

## 7. Good to know

- **Ignore Selected Edges** makes vertices slide only on edges that leave the selection. Turn it on when a selection of several loops slides into itself.
- Snapping, the pivot point and the transform orientation are the ones you set in Blender's header.
- The Move, Rotate and Scale gizmos work too.

---

## 8. FAQ and troubleshooting

**G, R and S do what they always did.**
The switch is off, or you're not in Edit Mode.

**A vertex won't move.**
It has no edge going that way. Drag in another direction, or turn Ignore Selected Edges off.

**Which systems did you test?**
I tested it in Blender 4.5, 5.2 and 5.3 on Linux. It has no system-specific parts, so Windows and macOS should work the same.

---

## 9. Support

Something acting weird? Message me through the store where you got it.
