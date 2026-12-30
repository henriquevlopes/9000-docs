# Gradient9000 — User Manual

*Version 1.6.0 · Adobe Substance 3D Painter 12.x*

Welcome, operator. Gradient9000 adds the gradient tool Painter never had: click on your model, drag, let go. The gradient lands exactly where you dragged, and you watch it happen live. Or drop up to 8 colour points and let them blend. One drag. Done. Back to texturing.

![Dragging a gradient onto a character](store/gradient9000/v150/anim_linear.gif)

---

## 1. Install (about 30 seconds)

1. Close Painter.
2. Unzip and copy the **Gradient9000** folder into:
    - Windows: `Documents\Adobe\Adobe Substance 3D Painter\python\plugins\`
    - macOS: `~/Documents/Adobe/Adobe Substance 3D Painter/python/plugins/` (not tested yet)
3. Start Painter.

**Updating from an older version?** Copy the new folder over the old one. Your gradients keep working. The tool brings old ones up to date the first time you edit them.

---

## 2. Where's the button?

On the left side of Painter, right under its own tools. That small extra toolbar is called **9000**, and the **Gradient** button in it looks like a little gradient.

![The Gradient button on the left side of Painter, under Painter's own tools](store/gradient9000/v151/where_is_the_button.png)

1. Look for the 9000 toolbar. Not there? Open the **Python** menu at the top of Painter, untick **Gradient9000** and tick it again.
2. Open a project. The button is greyed out until you do.
3. Click the **Gradient** button. A thin orange frame around the 3D view means the tool is on.
4. Drag on your model.

You can drag the 9000 toolbar to any side of the window and it stays there. If you have other 9000 plugins, their buttons sit in the same toolbar.

**Gone after baking?** You have version 1.5.1 or older. Painter 12.2 hides the toolbar in Baking mode and doesn't bring it back. Version 1.5.2 fixes that: download it again from your Gumroad library. Until then: **Python** menu, untick **Gradient9000**, tick it again.

---

## 3. Quick start: your first gradient

1. Select a layer's **mask** in the Layers panel (or select nothing at all).
2. Click the **Gradient** button on the left, under Painter's own tools ([picture](#s2)).
3. Press on the model where the gradient should start (**A**).
4. Drag to where it should end (**B**) and let go.

Black at A, white at B. That's the whole ritual.

Want to move it? Grab the **A** or **B** point and drag it. Want a totally new direction? Just drag again.

Coming back to it later? Select the gradient and click **Edit Points** at the top of Painter's Properties panel. The points are back, ready to drag.

---

## 4. Where the gradient goes

Gradient9000 looks at what's selected in the Layers panel:

- **A mask** (or an effect inside a mask): the gradient goes into that mask, black at A, white at B. Nothing already there is removed.
- **A layer** (not its mask): a colour gradient in the layer's Base Color, with 2 to 8 colours.
- **Nothing**: a new fill layer with the gradient in its mask.
- **A gradient made by the tool**: dragging again moves it. Your settings stay.

---

## 5. The controls

### Top bar (while the tool is on)
- **Linear / Radial / Mirrored**: the three shapes. Same drag for all of them.
- **Multi-point**: colour points instead of a drag. It has its own section below.
- **Invert**: swaps the ends in one click.
- **Per element**: every separate piece of the mesh gets the whole gradient. Linear only.
- **Extend ends**: carries the end colours on past A and B. Linear only, off by default.
- **Perceptual**: makes the middle of a gradient look mid-grey to your eye, not just to the maths. Off by default.
- **Colors** (Base Color gradients only): **−** and **+** to remove or add colours (2 to 8), click a swatch to change it.

![Linear, Radial and Mirrored on the same character](store/gradient9000/v150/2_shapes.png)

### Extend ends
With the switch off, the gradient runs from A to B and stops there: past the ends, your layer stays as it is. With it on, the first colour carries on before A and the last one after B, over the whole model. Switching it converts the selected gradient, and one undo takes it back.

![Extend ends, off and on](store/gradient9000/v140/extend_ends.gif)

### Per element
A sleeve, a shoe, a button: each piece runs from A to B on its own. Only the direction of your drag counts. The first time on a mesh it takes a few seconds to find the pieces. After that it's instant. Mirrored parts that share the same UVs share one gradient.

![The same gradient with Per element off and on](store/gradient9000/v150/3_per_element.png)

### Properties panel (new in 1.5.0)
Select a gradient in the Layers panel and an **Edit Points** button shows up at the top of Painter's Properties panel.

- **Edit Points**: turns the Gradient tool on and shows that gradient's points in the 3D view. Drag them, or change their colours.
- **Done**: the same button while the tool is on. Click it to turn the tool off again.

It's there for every gradient made with Gradient9000, in a mask or in a layer. It only shows while a gradient is selected.

![The Edit Points button in Painter's Properties, before and after clicking it](store/gradient9000/v150/edit_points.png)

### In the 3D view
- **Drag** from A to B: place a gradient.
- **Drag the A or B point**: move one end.
- **W**: show or hide the X / Y / Z arrows on the point. Drag an arrow to move the point along that line only.
- **Slide the colour dots** on the line: move the colour stops, even past each other.
- **Double-click or middle-click** a point: change its colour, in Painter's own colour picker.
- **Esc or right-click during a drag**: cancel. Nothing is left behind.
- **Esc, right-click, or the button again**: turn the tool off.
- **Alt + drag**: still moves the camera, as always.

A thin orange frame around the 3D view means the tool is on. It turns itself off when you pick a layer that has no gradient, or one of Painter's own tools.

### Move gizmo (new in 1.6.0)
Click point A or B and press **W**, or use the round gizmo button next to the point. Three arrows appear: red is X, green is Y, blue is Z.

- **Drag an arrow**: the point moves along that axis and nothing else, also when it's off the model.
- **Drag the point itself**: moves it freely, as always.
- **W again**: hides the arrows.
- An arrow that points straight at you is left out. Turn the camera a little and it comes back.

W is also Painter's own Move shortcut. While the Gradient tool is on, W belongs to the points. Turn the tool off and Painter has it back.

![The X, Y and Z arrows on point A](store/gradient9000/v160/move_gizmo.png)

---

## 6. Buttons on the points

Hover a point and small round buttons appear around it, so you don't have to travel to a panel. Hover a button to see what it does.

- **Click buttons**: colour, invert, show or hide, duplicate, add a colour, delete. You get the ones that make sense for that point.
- **Value buttons**: Balance and Contrast on A and B, Spread and Softness on Multi-point. Drag left or right on the button, or use the mouse wheel over it. Each change is one undo step.

**Balance** pushes the colours towards A or B. **Contrast** makes each transition sharper, and every colour keeps its place on the line. Your colours always stay between A and B.

---

## 7. Multi-point

Pick **Multi-point** in the top bar and click the model. Each click drops a colour point, up to 8. They blend smooth and saturated, never through mud-grey.

![Dropping colour points on a character](store/gradient9000/v150/anim_multipoint.gif)

- **Click the model**: adds a point. Or press, drag and let go to place it exactly.
- **Drag a point**: moves it.
- **Mouse wheel over a point**: its spread, how far that colour reaches. A dashed ring shows it.
- **Right-click a point**: change its colour, duplicate it or delete it.

In the top bar:

- **Vivid**: on, colours stay saturated where they blend. Off, a plain mix.
- **Soft**: how smoothly all the colours blend.
- **Spread**: the reach of the selected point.
- **Options** (four little squares): choose which of the Red, Green, Blue and Alpha channels the gradient writes, and turn on the X / Y / Z arrows (or press **W**) that move a point along one axis.
- **Swatches**: one per point. Click one to change its colour. Its arrow turns the point off, duplicates it or deletes it.

![Four colour points, with the round buttons around one of them](store/gradient9000/v150/4_multipoint.png)

---

## 8. Edit it without the plugin

Everything the tool makes is a Painter layer you can tweak by hand, plugin or no plugin.

- **Linear**: a normal Painter fill with Gradient Linear 1 in planar projection. Move, turn or scale it with Painter's own gizmo. In a layer's Base Color, the colours, Balance and Contrast sit in that same fill, in Properties.
- **Radial, Mirrored and Linear with Per element**: one filter called Gradient A to B, with Shape, Point A, Point B, Invert, Balance, Contrast, Perceptual and the colours in Properties.
- **Multi-point**: one filter too, with every point's colour, spread and position in Properties.

The filters are saved inside your project, so a teammate without Gradient9000 sees the same result and keeps working.

![A linear gradient in Painter's Layers and Properties panels](store/gradient9000/v150/5_painter_layers.png)

---

## 9. Speed notes

Gradient9000 was built to stay out of your way:

- **Quiet when off.** With the tool off, the plugin only keeps its gradients in step with what you change in Properties. Painter stays as fast as before.
- **Nothing runs when a project opens.** The model is read when you click the Gradient button.
- **One drag = one undo.** No history spam.
- The first gradient of a session can take about a second while Painter loads its own gradient. After that: instant.

---

## 10. Tips

- **Keep your tweaks.** Change Tiling, extra colour stops and so on in Properties. Dragging the gradient again only moves it. Your tweaks stay.
- **Start in the void.** A drag can start off the model. A and B then sit on a plane facing the camera, handy for big sweeps across the whole object.
- **Stack them.** Add a gradient to a mask that already has effects and it goes on top in Multiply, so nothing you built is lost.
- **Ortho works too.** The tool works in perspective and orthographic views.

---

## 11. FAQ and troubleshooting

**I don't see the button.**  
It's on the left side of Painter, right under its own tools ([picture](#s2)). Not there? Open the **Python** menu, untick **Gradient9000** and tick it again. Not in that menu? Check the folder is called `Gradient9000` and sits directly inside `python/plugins/`, not inside another folder.

**The button is there, but I can't click it.**  
Open a project first. It stays greyed out until then, like Painter's own tools.

**Do I need to bake mesh maps?**  
No. The gradients read the model's position straight from Painter.

**My mask gradient won't take colours.**  
Masks are always black to white. For colours, select the layer itself (not its mask) before dragging.

**My gradient stops at A and B. Can it cover the whole model?**  
Yes. Turn on **Extend ends** in the top bar.

**Per element and Extend ends are gone from the top bar.**  
They only work with Linear. Extend ends also hides while Per element is on.

**Where did the Light tool go?**  
It left in 1.2.0. Gradient9000 is all about gradients now.

**Can a teammate without the plugin open my file?**  
Yes. They see the same result and can edit it by hand in Painter.

**Does it slow Painter down?**  
Not when the tool is off.

**Which Painter versions?**  
Tested on Substance 3D Painter 12.2 on Windows. macOS is not tested yet.

---

## 12. Support

Something acting weird? Send me a message through Gumroad and I'll help. For a bug, please attach Painter's log file:

`%LOCALAPPDATA%\Adobe\Adobe Substance 3D Painter\log.txt`

Happy dragging. 🟧

*Adobe and Substance 3D Painter are trademarks of Adobe Inc. Gradient9000 is an independent plugin, not made by or affiliated with Adobe.*
