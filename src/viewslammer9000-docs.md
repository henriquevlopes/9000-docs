# View Slammer 9000 — User Manual

*Version 2.1.1 · 3ds Max 2024–2027 · Windows*

Hey operator. View Slammer 9000 snaps your view to Front, Back, Left, Right, Top or Bottom without leaving the mouse. No ViewCube, no hunting for keys. Orbit, tap Alt, slam.

---

## 1. Install (about 30 seconds)

1. Close 3ds Max.
2. Unzip anywhere and double-click **install.bat**.
3. Type the number of your Max version and press Enter (or **A** for all of them).
4. Start Max. The plugin loads on its own.

**Check it worked:** press **F11** to open the MAXScript Listener. You should see:
`[ViewSlammer] View Slammer 9000 GUP loaded.`

**Manual install:** copy the `ViewSlammer9000.gup` from the matching `maxYYYY` folder into
`%LOCALAPPDATA%\Autodesk\3dsMax\<YEAR> - 64bit\ENU\plugins\` and restart Max.

---

## 2. How to slam

1. Start orbiting with the **middle mouse button** (no Alt yet).
2. While still dragging, press **Alt**.
3. The view jumps to the closest standard view and frames your selection (or the whole scene if nothing is selected). A small label shows which view.
4. Let go. The view stays there.

![Orbit, tap Alt, and the view snaps to Top](store/viewslammer9000/manual/slam.png)

**Normal orbit still works:** hold **Alt first**, then the middle mouse button. That's Max's own orbit, untouched.

---

## 3. Perspective / Orthographic

**Alt + middle-click** (press and release, no drag) switches the active view between Perspective and Orthographic.

---

## 4. Good to know

![The six views: Front, Back, Left, Right, Top and Bottom](store/viewslammer9000/manual/six_views.png)

- Orbiting towards a corner? The closest view wins.
- Works in any viewport, any layout.
- Camera and light views are left alone.
- Native C++ plugin: zero script overhead, Max stays fast.
- Select what you want framed *before* you slam.

---

## 5. FAQ and troubleshooting

**"Copy failed" during install.**
Max is open with the plugin loaded. Close it and run the installer again.

**No line in the Listener.**
Check `ViewSlammer9000.gup` is in the plugins folder above, and that Max was fully closed and reopened.

**It snaps when I just want to orbit.**
Press Alt *before* the middle mouse button. The snap only fires when Alt comes during a middle-mouse drag.

**The view zooms after snapping.**
That's on purpose: it frames your selection. Select the object you want framed first.

**Mac?**
3ds Max is Windows only, so View Slammer is too.

---

## 6. Uninstall

Run **uninstall.bat** and pick the Max version (or **A** for all). Or delete `ViewSlammer9000.gup` from the plugins folder.

---

## 7. Support

Questions or a weird snap? Message me through Gumroad.

Now go slam some views. 🟧
