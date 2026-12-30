# MatCap 9000 — User Manual

*Version 1.2.1 · Blender 4.2 or newer*

Hey operator. MatCap 9000 makes matcaps inside Blender. You move three lights around your model, tune them, and keep the look.

---

## 1. Install (about 30 seconds)

1. In Blender, open **Edit > Preferences > Add-ons**.
2. Click the small arrow in the top right corner and choose **Install from Disk**.
3. Pick the zip. Don't unzip it. Then turn on **MatCap9000** in the list.

**Check it worked:** press **N** in the 3D view. The sidebar has a **MatCap9000** tab.

**Updating?** Install the new zip over the old version, then restart Blender.

---

## 2. Your first matcap

1. Open the **MatCap9000** tab and click **Edit Mode**.
2. Pick what you want to see the matcap on, and confirm.
3. Drag the points around until the light looks right.
4. Click **Edit Mode** again to leave.
5. Type a name and click **Add to Blender Matcaps**.

---

## 3. Edit Mode

![Edit Mode with the light points around the model](store/matcap9000/manual/edit_mode.png)

The **Key**, **Fill** and **Rim** lights are three points around your model.

- **Drag a point** to move its light. Hold **Shift** for small moves or **Ctrl** to snap. **Esc** or right-click cancels.
- **Rest the mouse on a point**, or click it, to open its settings. Click elsewhere or press **Esc** to close them.
- **Leave** with the **Edit Mode** button, or with the **Matcap** button in the header of the 3D view.

---

## 4. With or without a model

![The question when you enter Edit Mode](store/matcap9000/manual/question.png)

Edit Mode asks what to preview on: your selected model, a sphere or Suzanne.

![A sphere added for the preview](store/matcap9000/manual/sphere.png)

The sphere and Suzanne are only there while you work. When you leave they are removed, and your view and selection go back to how they were.

---

## 5. Material and lights

- **Material & Specular**: the base color, plus the color, intensity and glossiness of the highlight.
- **Key Light**: the main light.
- **Fill Light**: softens the dark side.
- **Rim Light**: the glow on the edges. In the center it is even all around. Move it, and the glow gathers on that side.

Every light has a position, a color, a strength and **Sharpness**. More sharpness makes the light tighter without making it brighter.

---

## 6. Presets and preview

- **Base Presets**: Studio Clay, Glossy Plastic, Brushed Metal, Soft Ceramic and Warm Bronze. A preset replaces your current settings and fills in its name, unless you typed your own. Ctrl+Z brings them back.
- **Show in Viewport**: a small preview sphere in the corner of the 3D view.
- **Preview on Model**: your models show the matcap while you work. Turn it off and your old shading is back.

---

## 7. Use your matcap

- **Add to Blender Matcaps** puts it with the others in **Viewport Shading > MatCap**.
- **Save Matcap to File** writes a 512 x 512 PNG for ZBrush, Unreal, Unity or anything else that takes a matcap.

---

## 8. FAQ and troubleshooting

**I don't see the points.**
Check that Edit Mode is on and that Gizmos are on in the header of the 3D view.

**My sphere is gone.**
The sphere from Edit Mode is only for the preview. Add your own sphere and select it if you want to keep it.

**Which systems did you test?**
I tested it in Blender 4.2 and 5.3 on Linux, and installed it in 5.3 on Windows. I have not tested it on a Mac.

---

## 9. Support

Something acting weird? Message me through the store where you got it.
