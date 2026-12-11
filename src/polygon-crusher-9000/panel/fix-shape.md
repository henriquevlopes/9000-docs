# Fix Shape

Smooth, flatten or copy the shape of a bad spot. Open it from
**Clean Up > Shape**.

![Clean Up › Shape](../assets/panel-tool-shape.png)

## Fix a zone

1. Pick what the zone should become in the list.
2. Press **Draw**, then pick the zone: draw a loop round it holding the left
   mouse button, or select faces in Edit Mode first.

| Shape | What it does |
|---|---|
| **Remove Bump** | Takes a bump, a lamp or a hook off: the zone is laid into the surface round it, and its texture healed from round it. |
| **Smooth** | Takes noise and bubbles out, keeps the curve. |
| **Flat** | Lays the zone on one flat plane: doors, walls, table tops. |
| **Hard Edge** | Two flat sides with a straight edge between them, the edge marked Sharp. |
| **Cylinder** | Wheels, pipes, posts. |
| **Sphere** | Balls, domes, knobs. |
| **Box** | Boxes and blocks, its edges marked Sharp. |

While a tool is on, a red line at the top says so and how to stop it.
<kbd>Ctrl</kbd>+<kbd>Z</kbd> undoes the last fix; <kbd>Enter</kbd> or
<kbd>Esc</kbd> ends.

## Copy from another part

**Copy** rebuilds a damaged part from a good copy of it. The list beside it
says where from:

- **Pick**: draw the bad zone, then click the good part.
- **Mirror X / Y / Z**: the other side of the model, across that axis.

With **Texture Too** on (default), the texture comes along with the shape.
