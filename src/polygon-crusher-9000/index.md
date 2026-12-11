# Polygon Crusher 9000

![Polygon Crusher 9000](assets/PolygonCrusher9000_header.jpg)

## What is it?

Polygon Crusher 9000 is a Blender add-on that puts heavy models on a diet.
Millions of triangles go in, a light model comes out, and it still looks
like the original. It does two jobs:

- **Crush** cuts the triangle count and keeps the shape, the shading, the
  textures and the hard edges.
- **Quadify** rebuilds the model as clean, even quads, at the count you ask
  for.

Around those two buttons sits a whole workshop for scans: find and cut the
ground, glaze a car's windows, smooth out a bad patch, heal a smeared
texture, then export straight to Unity, Unreal, Godot, the web or a 3D
printer. The original is always kept, so nothing you try is final.

Built for 3D scans, sculpts, AI models, hard-surface and CAD parts,
clothing, and game LODs.

[Quick Start](quick-start.html) · [What's New](whats-new.html) · [The Panel](panel.html) · [Limits](limits.html)

## Simple or Pro

The panel has two faces. Flip the **Pro** switch in the panel header.

- **Simple**: pick Crush or Quadify, the amount, what to keep, press the
  button. That's the whole game.
- **Pro**: the same, plus four steps that walk you from a raw scan to
  finished files: **Clean Up**, **Reduce**, **Polish** and **Export**.
  Only the step you are on is shown, so it never turns into a wall of
  buttons.

## Features

- **Crush or Quadify** with an exact amount: ask for 6,298 triangles, get
  6,298. See [Reduce](reduce.html) and [Quadify](remesh.html).
- **Model types**: Auto, Scan, AI, CAD, Hard Surface, Organic or Cloth, each
  with the method made for it. See [Model Types](source-types.html).
- **Keep what matters**: Shading, Textures, Sharps and Symmetry. See
  [Hard Surface and Sharps](hard-surface.html).
- **Check Model**: holes, cracks, spikes, flipped and hidden faces shown in
  colour on the model, fixed in one click. See [Clean Up](clean-up.html).
- **Cut**: find the ground, walls and loose bits, cut a base, or draw a shape
  round anything that should go. See [Cut](cut.html).
- **Fill**: glass for windows, chrome for shiny metal, a see-through card for
  grilles and nets. **Find Windows** glazes a scanned car by itself. See
  [Fill](fill.html).
- **Fix Shape**: take a bump off, smooth, flatten, rebuild as a cylinder,
  sphere or box, or copy the good side over the bad one. See
  [Fix Shape](fix-shape.html).
- **Fix Texture**: heal, clone, fix colour, shadows, shine and stretching on
  the scan's own texture. See [Fix Texture](fix-texture.html).
- **Polish**: finds folds and points off the surface on the result and
  smooths just those spots. See [Polish](polish.html).
- **Bake** a normal map and a base colour map onto the result. See
  [Bake Maps](bake-maps.html).
- **Export** for Unity, Unreal, Godot, the web, Sketchfab, AR, VR or a 3D
  printer, with LODs and collision shapes. See [Export](export.html).
- **Rigs, shape keys and vertex colours** come along. See
  [Rigs, Shape Keys and Vertex Colours](carry-over.html).
- **Import and Crush**: crush an OBJ, PLY or STL straight from disk, for
  scans too big for Blender's importers. See [Import and Crush](import-crush.html).
- **Show Original** and **Revert**: flip between result and original, or
  throw the result away. See [Compare and Revert](revert.html).
- **Works on what you see**: modifiers are included, the original keeps
  its stack. While it works the button turns into a progress bar and
  **Cancel** (or <kbd>Esc</kbd>).

## Requirements

| | |
|---|---|
| **Blender** | 4.2 or later. Tested on the newest Blender (5.3). |
| **OS** | Windows (x64), Linux (x64; ARM64 for Crush only), macOS (Apple Silicon and Intel) |
