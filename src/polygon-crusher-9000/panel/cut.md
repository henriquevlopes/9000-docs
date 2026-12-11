# Cut

Leave the ground, windows or a part out of the result. Open it from
**Clean Up > Cut**.

![Clean Up › Cut](../assets/panel-tool-cut.png)

Nothing is deleted while you work. Cut only **marks** parts. Every Crush and
Quadify then leaves them out by itself, and the original stays whole. The
marked parts show in colour on the model; the eye beside the status line
hides or shows that colour.

## Draw and Edit

**Draw** starts Draw Shape: click points on the model to outline what should
go.

| Do this | To get |
|---|---|
| Click | a sharp corner |
| <kbd>Shift</kbd> + click | a smooth curve point |
| <kbd>Ctrl</kbd> + click | a straight side |
| Drag while placing a point | a curve point |
| Hold <kbd>O</kbd> and drag | an ellipse (<kbd>Shift</kbd>: a circle) |
| Click the first point | close the shape |
| <kbd>E</kbd> | make it a **Keep** shape: what's inside stays, whatever else cuts it |

A closed shape stays editable: drag a point to move it, click a side to add
a point, <kbd>Shift</kbd> + click a point to switch corner and curve,
<kbd>X</kbd> deletes a point, hold <kbd>Space</kbd> to move the whole shape.
Click inside an older shape to edit it again.

Click anywhere off the shape (or press <kbd>Enter</kbd>) to finish it. The
tool stays on, ready for the next shape: just click the next window's
points. Each shape is one undo step. **Right-click** or <kbd>Esc</kbd> stops.

**Edit** picks shapes in the viewport: the one under the mouse lights up and
a click selects it. Orbit, pan and zoom work as usual. <kbd>Esc</kbd> or the
button again ends it.

## Ground, Base and Walls

- **Ground** finds the floor the model stands on (the sand under a scanned
  car, a table top) and marks it to be cut. The tyres' bottoms left open by
  the cut are closed with a cap coloured like the faces round it.
- **Base** cuts off the base the object stands on (a statue's plinth, a
  turntable) at the line where the base turns into the object. It makes a
  Cut Shape: drag its arrows to move the line up or down.
- **Walls** (on by default) makes Ground also look for walls and backdrops
  the model was scanned against, and for loose bits lying around it (stones,
  bushes).

Everything found is listed with its share of the model. The eye on each row
keeps it or cuts it.

## Paint

**Paint** opens Weight Paint on the cut group: paint over what should go.
**Add** and **Erase** switch the brush, **Done** (or a right-click) goes back.
In Edit Mode, **Add Selection** cuts the selected faces and **Keep
Selection** keeps them.

## Repair Holes

On by default. Each cut is made exactly along its line, what shows through
the hole is taken out too, and the hole is closed with a surface in the
colour round it. Off: the parts are only removed and the mesh is left open.

## The list of shapes

Every shape you drew is listed: **+** for Keep shapes, **-** for cuts. Click
a name to select it, the eye hides it (a hidden shape cuts nothing), the
**X** deletes it.

## Preview and Clear

Once something is marked, two buttons appear:

- **Preview** shows how the model will look with the parts cut and the
  windows glazed, before Crush or Quadify. Click it again to go back and
  change the cuts. It's only a look: nothing is kept.
- **Clear** removes every cut and window shape of the model (painted, found
  and drawn). Crush and Quadify use the whole model again.

## Cut Shapes

Select a shape (click its name, or use **Edit**) and the panel shows only
that shape:

- **Cut / Keep**: cut what's inside, or protect it from every other cut.
- **Depth**: how far the shape reaches in front of and behind the surface
  you outlined. Small takes only that surface (the glass); bigger goes
  deeper (the seats behind it).
- **Repair Hole**: close this cut's hole in the colour round it.
- **Fill** (for Fill shapes): Glass, Chrome, Card or Colour Around, with
  their own settings. See [Fill](fill.md).
- In the viewport: the ring moves it, the dial turns it, the red arrow sets
  the depth and the blue arrow the size.
- **Edit Points** reshapes the outline, the bin deletes the shape (what it
  cut comes back).
- **Done: back to <model>** returns to the model. The shape stays and keeps
  cutting.
