# Gradient9000 — User Manual

*Version 1.0.2 · Adobe Substance 3D Painter 12.2*

Welcome, operator. Gradient9000 adds the gradient tool Painter never had: click on your model, drag, let go. The gradient lands exactly where you dragged, and you watch it happen live. It also aims Painter's lights the same way. One drag. Done. Back to texturing.

![Dragging a gradient onto a sphere](https://henriquevlopes.github.io/gradient9000-docs/store/v103/gif_linear.gif)

---

## 1. Install (about 30 seconds)

1. Close Painter.
2. Unzip and copy the **Gradient9000** folder into:
    - Windows: `Documents\Adobe\Adobe Substance 3D Painter\python\plugins\`
    - macOS: `~/Documents/Adobe/Adobe Substance 3D Painter/python/plugins/` (not tested yet)
3. Start Painter.
4. Look at the **Tools bar** on the left: two new buttons sit right below the Pen. That's us.

**No buttons?** Open the **Python** menu and tick **Gradient9000**.

---

## 2. Quick start: your first gradient

1. Select a layer's **mask** in the Layers panel (or select nothing at all).
2. Click the **Gradient** button in the Tools bar.
3. Press on the model where the gradient should start (**A**).
4. Drag to where it should end (**B**) and let go.

Black at A, white at B. That's the whole ritual.

Want to move it? Grab the **A** or **B** handle and drag it. Want a totally new direction? Just drag again.

Coming back to it later? Select the gradient and click **Edit Points** at the top of Painter's Properties panel. The points are back, ready to drag.

---

## 3. Where the gradient goes

Gradient9000 looks at what's selected in the Layers panel:

- **A mask** (or an effect inside a mask): the gradient goes into that mask, black at A, white at B. Nothing already there is removed.
- **A layer** (not its mask): a colour gradient in the layer's Base Color, with 2 to 8 colours.
- **Nothing**: a new fill layer with the gradient in its black mask.
- **A gradient made by the tool**: dragging again moves it. Your settings stay.

---

## 4. The controls

### Tools bar
- **Gradient button**: turns the gradient tool on and off.
- **Light button**: turns the light tool on and off.

### Top bar (while the tool is on)
- **Linear / Radial / Mirrored**: the three shapes.
- **Invert**: swaps the ends in one click.
- **Perceptual**: makes the middle of a gradient look mid-grey to your eye, not just to the maths. On by default.
- **Colours** (Base Color gradients only): **−** and **+** to remove or add colours (2 to 8), click a swatch to change it.

### Properties panel (new in 1.5.0)
Select a gradient in the Layers panel and an **Edit Points** button shows up at the top of Painter's Properties panel.

- **Edit Points**: turns the Gradient tool on and shows that gradient's points in the 3D view. Drag them, or change their colours.
- **Done**: the same button while the tool is on. Click it to turn the tool off again.

It's there for every gradient made with Gradient9000, in a mask or in a layer. It only shows while a gradient is selected.

![The Edit Points button in Painter's Properties, before and after clicking it](store/gradient9000/v150/edit_points.png)

### In the 3D view
- **Drag** from A to B: place a gradient (or aim a light).
- **Drag the A or B handle**: move one end.
- **Slide the small diamonds** on the line: move the colour stops.
- **Double-click or middle-click** a handle: pick its colour.
- **Esc or right-click during a drag**: cancel. Nothing is left behind.
- **Esc, right-click, or the button again**: turn the tool off.
- **Alt + drag**: still moves the camera, as always.

![Gradient with several colours](https://henriquevlopes.github.io/gradient9000-docs/store/v103/gif_colors.gif)

---

## 5. The Light tool

Click the **Light** button, then drag from where the light should come **from** (A) towards where it should go (B). The surfaces facing A light up.

- If the selected layer already holds a supported light, the drag turns it.
- If not, a small menu pops up when you let go: pick what to make.
- Only the light's direction changes. Highlight, attenuation and the rest stay yours.

**Supported:**

- Generators: Light, World Space Normals, Mask Editor, Position
- Filters: Baked Lighting Environment, Baked Lighting Stylized, Stylization

**Needs baked mesh maps.** These generators read the World Space Normal map, so bake first (Texture Set Settings > Bake Mesh Maps). The Gradient tool needs no bakes at all.

![Aiming a light by dragging](https://henriquevlopes.github.io/gradient9000-docs/store/v103/gif_light_generator.gif)

---

## 6. Speed notes

Gradient9000 was built to stay out of your way:

- **Zero cost when off.** Nothing of the plugin runs while its tools are off. Painter stays exactly as fast as before.
- **Fast picking.** The live preview keeps up with your mouse, even on heavy meshes.
- **One drag = one undo.** No history spam.
- The first gradient of a session takes about a second while Painter loads its gradient. After that: instant.

---

## 7. Tips

- **Keep your tweaks.** Change Hardness, Tiling, extra colour stops and so on in Painter's properties panel. Dragging the gradient again only moves it; your tweaks stay.
- **Start in the void.** A drag can start off the model. A and B then sit on a plane facing the camera, handy for big sweeps across the whole object.
- **Stack them.** Add a gradient to a mask that already has effects and it goes on top in Multiply, so nothing you built is lost.
- **Ortho works too.** Both tools work in perspective and orthographic views.

---

## 8. FAQ and troubleshooting

**I don't see the buttons.**  
Open the **Python** menu and tick **Gradient9000**. Still nothing? Check the folder is called `Gradient9000` and sits directly inside `python/plugins/`, not inside another folder.

**The light result looks flat.**  
Your texture set needs baked mesh maps. Bake them (Texture Set Settings > Bake Mesh Maps) and drag again.

**My mask gradient won't take colours.**  
Masks are always black to white. For colours, select the layer itself (not its mask) before dragging.

**Can a teammate without the plugin open my file?**  
Yes. Gradient9000 only uses Painter's own layers, generators and filters. Nothing extra is saved in the file. They see the same result and can keep working.

**Does it slow Painter down?**  
No. When the tools are off, nothing runs.

**Which Painter versions?**  
Tested on Substance 3D Painter 12.2 on Windows. macOS is not tested yet.

---

## 9. Support

Something acting weird? Send me a message through Gumroad and I'll help. For a bug, please attach Painter's log file:

`%LOCALAPPDATA%\Adobe\Adobe Substance 3D Painter\log.txt`

Happy dragging. 🟧

*Adobe and Substance 3D Painter are trademarks of Adobe Inc. Gradient9000 is an independent plugin, not made by or affiliated with Adobe.*
