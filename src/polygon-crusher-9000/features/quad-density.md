# Quad Density and Flow Guides

Quad Density lets you paint where Quadify should use smaller or larger
quads: smaller on a face, hands or a logo; larger on a flat back, the
underside or parts nobody sees. It's in **Reduce > Settings > Detail** and
only shows while **Quadify** is picked.

The quad count stays what you asked for. Smaller quads in the painted area
mean slightly larger ones in the rest of the model, and the other way round.


## How to use it

1. In **Reduce**, pick **Quadify**.
2. Open **Settings** and turn on **Paint Quad Density**.
3. Click **More** to paint smaller quads, or **Less** to paint
   larger quads. Blender opens Weight Paint on its own group
   (**Quad Density** or **Quad Density Less**). The button of the group you
   are painting stays pressed, and you can switch between the two.
4. Paint **red** where you want the change. Soft paint gives an in-between
   size with a smooth change at the edge.
5. Click **Done**, then **Quadify**.

## Strength

**Strength** (1 to 8, default 3) says how many times smaller (More Detail) or
larger (Less Detail) the quads get where you painted at full weight. 3 means
up to three times.

## Good to know

- It works with a Mirror modifier (paint one half, both get it), with
  **Symmetry**, and on sewn garments and many-part models.
- On a scanned human with the head painted **More Detail**, the head came out
  with quads half the size (four times as many) for the same 2,000 quads
  overall. Painted **Less Detail**, the quads were almost twice as large.
- A part smaller than one of the big quads (fingers, a fist) loses its shape
  under Less Detail. Leave small parts unpainted, or lower **Strength**.

## Flow Guides

Want the loops to run a certain way, round an eye or along a limb? Draw it.

1. In **Reduce > Settings > Detail** (Quadify), find **Flow Guides** and press
   **Draw**.
2. Draw strokes on the model where quad loops should run.
3. Press **Done**. The row shows how many guides the model has; the bin
   deletes them all.

The guides are stored on the model, so they still apply when you come back
later. If Simple mode is on and the model has guides, the panel says they
still apply.
