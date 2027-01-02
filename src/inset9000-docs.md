# Inset9000 — User Manual

*Version 1.0.0 · 3ds Max 2024–2027 · Windows*

An inset that doesn't trip over its own corners. Round corners stay round, sharp ones merge instead of crossing, narrow parts close, and a shape splits in two when it has to.

---

## 1. Install (about 30 seconds)

1. Close 3ds Max.
2. Unzip anywhere and double-click **install.bat**.
3. Press **I**, then the number of your Max version (or **A** for all of them).
4. Start Max.

To remove it, run **install.bat** again and press **U**.

---

## 2. Your first inset

1. Take an **Editable Poly** or **Edit Poly**, go to **Polygon** mode and select some polygons.
2. Press **I**. A box at the top of the viewport shows your values and every key.
3. Move the mouse toward the middle of the selection.
4. Click to keep it. Right-click or **Esc** to cancel.

![The I key in the viewport, with the box that shows the keys](store/inset9000/manual/tool.png)

On an Editable Poly the mesh itself changes. On an Edit Poly, an **Inset9000** modifier goes on top, so you can change it later.

Outside Polygon and Element mode, **I** is still Max's own Pan Viewport.

---

## 3. The keys

| Key | What it does |
|---|---|
| **0–9** | Type an exact amount. Backspace goes back to the mouse |
| **Tab** | Type the second number: the height, or the gap depth |
| **Ctrl** | Hold and move up or down: height, or gap depth |
| **Shift** | Hold to go slowly |
| **I** | Inset by Group, Polygon, Smoothing Group or Material ID |
| **Up / Down** | More or fewer segments |
| **O** | Outset: the ring goes round the outside |
| **G** | Gap: the ring sinks, for panel lines |
| **B** | Include borders: open edges of the mesh move too, or stay |
| **R** | What stays selected: the inside, the ring or both |
| **Click, Enter, Space** | Keep it |
| **Right-click, Esc** | Cancel |

---

## 4. The modifier

**Modifier List > Inset9000** is the same inset with every value in the panel. It stays editable, and so does everything below it. It insets the polygons selected below it, or the whole object when you add it at object level.

![The Inset9000 rollout](store/inset9000/manual/panel.png)

- **Inset By**: Group, Polygon, Smoothing Group or Material ID.
- **Amount** and **Height**: how wide the ring is, and how far the inside goes up or down.
- **Segments**: several rings in one go.
- **Gap Depth**: the ring sinks into a groove with straight walls.
- **Outset**: the ring goes round the outside of the selection.
- **Include Borders**: untick it and open edges of the mesh stay where they are.
- **Select**: what the next modifier gets, the inside, the ring or both.
- **Override Ring Mat ID**: gives the ring a material of its own.

---

## 5. Good to know

- Texture coordinates, material IDs and smoothing groups are kept.
- On very heavy selections (tens of thousands of polygons), Inset By Polygon with segments or a gap is slow to drag. Type the number instead.
- I tested it in 3ds Max 2024 only. It's included for 2025, 2026 and 2027, and if something is off there, send me a message.

---

## 6. FAQ and troubleshooting

**"Install failed" or "Access denied".**
Max is open with the plugin loaded. Close it and run the installer again.

**I pans the view instead.**
You're not in Polygon or Element mode, or nothing is selected.

**Nothing happens when I press I.**
Click once in the viewport first, so it gets your keys.

**Mac?**
3ds Max is Windows only, so Inset9000 is too.
