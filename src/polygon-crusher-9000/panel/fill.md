# Fill

Close a hole or a cut part with a clean surface. Open it from
**Clean Up > Fill**.

![Clean Up › Fill](../assets/panel-tool-fill.png)

## Pick what goes in

Choose the fill first, then **Draw** a shape round the part (Draw works
exactly like in [Cut](cut.md#draw-and-edit)).

| Fill | For | What happens |
|---|---|---|
| **Glass** | windows, windscreens | The part is cut and the hole closed with a clear, dark, glossy pane. It keeps its own glass material, and the bake leaves it as glass. |
| **Chrome** | shiny metal the scanner could not read: rims, bumpers, mirrors | Nothing is cut. The surface inside the shape is smoothed and made metal. Set **Shine** (brushed to mirror) and **Tint** (Chrome, Gold, Copper, Dark Metal, or From Texture). |
| **Card** | grilles, nets, fences: parts thinner than the scanner can see | The melted lump inside the shape is cut and a flat card takes its place, with the photo on it, see-through where the photo shows holes. Set **Cut-out** (how much counts as a hole) and **Two Sided**. |
| **Colour** | any hole | The hole is closed with a surface in the colour round it. |

**Edit** picks a shape in the viewport to change it, and every fill shape is
listed below with its eye and **X**, as in Cut.

## Find Windows

**Find Windows** finds the large openings you see into the model through (a
scanned car's windows) and closes each with a Glass shape: a dark glass pane
that follows the body round it. The outline follows the window frame. It's a
good start, not gospel: a mirror or a door handle in front of the glass can
pull it off, so look at each one. Then:

- Delete a shape, or hide it with the eye, to leave that opening open.
- Set its Fill to **Colour Around** to close it with body colour instead.
- Reshape it with **Edit Points**.

!!! tip "One window is enough"
    Draw one Glass shape on a car and Crush or Quadify finds and glazes the
    other windows too (once: a shape you delete stays gone).

## A gap in the glass

If a pane can't reach its whole outline, the panel names it: "gaps in Glass 2
(raise Depth or redraw)". Pick that shape, raise its **Depth**, or draw it
again closer to the frame.

## Glass Shine and Paint Shine

Once the model has glass, a **Glass Shine** slider shows at the top of the
panel and in the Fill tool. Low is a dull, blurry sheen, high a sharp, strong
reflection. Every window on the model follows, also ones glazed later.

On a result, **Paint Shine** sits beside it. A scan comes in fully matt (0);
turn it up and the body shines like car paint (1).

!!! note "Torn glass after a Crush?"
    Check that window has a Glass shape. Windows with no shape keep the raw
    scan, and torn glass comes from the scan itself. **Find Windows** adds the
    missing ones.
