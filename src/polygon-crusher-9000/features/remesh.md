# Quadify (Quads)

**Crush** keeps the original surface and reduces its triangles.
**Quadify** throws the old triangles away and builds the model again from
clean, even quads. Use it when you want to keep editing the model, sculpt on
it, subdivide it or animate it. Use Crush when you need exact triangle
counts for a game, or when the original must stay exactly as it is.

Pick **Quadify** (in Simple, or in the Reduce step), set the amount, and
press the **Quadify** button.

![Reduce › Settings with Quadify picked](../assets/panel-reduce-quadify-settings.png)

---

## The count you ask for is the count you get

The amount works like Crush's (**Reduce** and the count beside it), but the
count is in quads: half the triangles the amount would keep. The quad engine on its own overshoots a
target by three or four times. Polygon Crusher searches for the setting that
lands on your number, and the result box tells you the real
count it reached (for example "4,329 faces, 88.9% quads"). If it had to
spend more quads to avoid damage, it says that too.

Models made of loose parts, or parts too small for a quad, come out with a
share of triangles joined into quads (often 60 to 90% quads).

Every loose part needs a few faces of its own, so a kit has a lowest count. A
set of poles with 1,862 loose parts can't go much below 6,400 faces, whatever
you ask for. **Details** in the result box says so. To go lower, delete the
small parts (bolts, clips) first.

## What is automatic

Quadify has very few switches because it looks at the model and decides:

- **CAD parts** (Model: Auto, CAD or Hard Surface). If the model is made of
  flat faces with round holes and straight walls, it builds a clean graded
  grid: flat faces stay flat, every hole is a closed round loop, and the hard
  edges get quad loops. The quads inside flat faces are evened out. Very low
  counts get a coarser all-quad grid. If the model needs more quads than you
  asked for, the status says so (a block with many holes needs at least about
  1,240). Models that are not flat faces with round holes use the general
  remesh.
- **Many-part models** (game weapons, kits of hundreds of parts). Each big part
  is remeshed on its own and checked against the original. Parts too small or
  thin for the quad size are simplified as triangles at their share of the
  budget, then paired into quads, so nothing vanishes.
- **Sewn garments** (Marvelous Designer, CLO). The panels are sewn together and
  remeshed in one run.
- **Scans.** Cracks between patches are closed first (the same repair as
  **Fill Holes** in Clean Mesh), so the quads no longer show every crack.
- **Faces pointing both ways** (common in 3D-print exports). They are turned to
  agree first, and the shading is copied from the fixed copy, so edges do not
  show dark nicks.
- **Thin walls and bars.** When most walls are about as thin as a quad, the
  result is also built from a simplified copy and the one that fits the
  original better is kept.
- **Sharp edges.** Hard edges come from your model: its smoothing groups,
  Sharp marks, Smooth by Angle or custom normals. They steer the quad loops:
  on a hard-surface model most of the sharp edges are followed by a loop.
  With **Sharps** on (Hard Surface and CAD), small round holes stay
  round and beveled corners stay crisp.
- **Damage repair.** If a remesh tears holes in a closed model, it tries again
  with more quads until the result is clean.
- **UVs and materials.** With **Textures** on, UVs and materials are carried to
  the result, and a bake is made automatically if the UV seams would leave
  cracks. Vertex colors are kept.
- **A stuck engine.** If the quad engine stops making progress, it is stopped
  and the next option is tried.

## The switches you have

- **Model** type: pick the right one. See [Model Types](source-types.md).
- **Shading**: the result takes the original's shading, so the surface still
  reads the same with far fewer faces.
- **Textures**: keep UVs and materials. With a bake on, you can also tick **Bake Into Kept UVs** to bake into the carried UV layout instead of
  a fresh unwrap. See [Bake Maps](bake-maps.md).
- **Sharps**: Hard Surface and CAD only.
- **Symmetry**: remeshes one half and mirrors it, so both sides have the same
  quads and the seam runs straight down the middle. It uses the axis you pick
  (X, Y or Z). When the two sides of the model don't really match (a posed
  scan, a jacket's wrinkles), it remeshes the whole model and says
  "Symmetry skipped, the two sides differ".
- **Rebuild Surface** (Settings > Detail): off by default. For hopeless input: triangle soups
  of loose strips, open or self-crossing models. It rebuilds a closed skin
  first, then remeshes it. Details finer than the skin and your Sharp marks
  are lost. With it off, nothing changes.
- **Remove Hidden Faces**: drops faces nobody sees from outside first, so the
  quads go where they show.
- **Adaptive Density**: more quads on curved and detailed areas, fewer on
  flat ones, like ZRemesher's Adaptive Size. **Strength** 1 to 5. It keeps
  the small quads the details need, so the count can come out higher than
  asked (a CAD block asked for 5,000 gives about 15,000).
- **Paint Quad Density** and **Flow Guides**: paint where quads get smaller
  or larger, and draw where loops should run. See
  [Quad Density and Flow Guides](quad-density.md).
- **Pre-compute** (gear menu): shows the quad loops and poles before you
  run. See [Options](../panel/options.md).

**Keep Original** works as in Crush, with one difference: Quadify leaves
the source in place, and **Revert** can't go back to it when Keep Original is
off (the panel shows a red warning).

Clean Mesh, Protect and the flat-area options are hidden while Quadify is
picked. LODs of a Quadify result are made at export, as a Crush of it.

After a Quadify the new mesh is selected and active. Quadify on a fresh
Quadify result asks first whether to remesh the original again (default)
or this result.

Quadify keeps the rig (vertex groups and Armature modifier) and shape keys,
so a character still moves with its skeleton.

## Best on, and not for

Quadify is best on scans, sculpts, organic shapes, garments and CAD parts. On a
hard-surface model with many bevels (a game weapon), Crush with **Sharps**
keeps the edges crisper, so use Crush there if crisp hard edges matter more
than quads.

The quad engine's result differs slightly between processors (Apple Silicon
and Intel, for example), because they round floating-point maths differently.
On your own computer, the same model with the same settings gives the same
mesh every time.

## Progress

While it runs, the button becomes **Cancel (Esc)** with a progress bar that
steps through Reading, Preparing, Quadifying, Building, Shading and Baking.
The slow steps run in small pieces, so Blender keeps redrawing.
