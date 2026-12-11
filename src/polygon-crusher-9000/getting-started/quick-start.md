# Quick Start

From heavy to light in under a minute. Press <kbd>N</kbd> in the 3D Viewport
and click the **Polygon Crusher 9000** tab.

## The 30-second crush (Simple)

![The Simple panel](../assets/panel-simple.png)

With **Pro** off in the panel header, the panel holds just what every run
needs:

1. **Select** one or more meshes. The panel shows the name and its triangles.
2. Pick **Crush** (fewer triangles) or **Quadify** (clean quads).
3. Pick the **Model** type, or leave it on **Auto**. Auto shows in grey what
   it took the model for. See [Model Types](../features/source-types.md).
4. Set how much: drag **Reduce** (90% = nine triangles out of ten go), or
   type the count you want beside it. The two follow each other.
5. Choose what to keep: **Shading**, **Textures** (only shown when the model
   has UVs), **Sharps** (Hard Surface and CAD) and **Symmetry**.
6. Press **Crush** (or **Quadify**).

The result lands in a **Crushed** collection, named `<original>_crushed`,
right where the original was. The original is hidden, not deleted. The line
under the button says what you got, for example "Done: 6,298 triangles
(-90%)". Click it to read the full report.

Not happy? **Revert** deletes the result and brings the original back.

!!! tip "Pro settings still on"
    If you switched something on in Pro and then went back to Simple, a box
    says so ("Pro settings still on") with a **Turn Off** button, so the
    result is only what the Simple panel shows.

## The full ride (Pro)

Flip **Pro** on and the panel becomes four steps in a row of tabs:
**Clean**, **Reduce**, **Polish** and **Export**. Only the step you are on
is shown. **Back** and **Next** move you along and never undo anything. A
tick on a tab means that step is done.

1. **[Clean Up](../panel/clean-up.md)** (optional): press **Check Model** to
   see holes, spikes and flipped faces in colour, then **Fix N Problems**.
   Below it, four hand tools: **Cut**, **Fill**, **Shape** and **Texture**.
   Skip the step if the model is already clean: Crush fixes the usual
   problems by itself.
2. **[Reduce](../panel/reduce.md)**: Crush or Quadify, the amount, and one
   **Settings** fold with the rest. Press the big button. It cleans, cuts
   and reduces in one go.
3. **[Polish](../panel/polish.md)** (optional): **Find Problems** compares
   the result with the original and **Fix All** smooths just those spots.
4. **[Export](../panel/export.md)**: pick who it's **For** (Unity, Unreal,
   Godot, Web, 3D Print...), a folder, and press **Export N Files**.

## Tips by model

**Scans and photogrammetry.** Model: **Scan**. In Clean Up, **Cut > Ground**
removes the floor it was scanned on. Keep **Textures** on to keep the photo
texture, or bake it in Reduce > Settings > Bake.

**Scanned cars.** **Fill > Find Windows** finds the windows and closes each
with a glass pane. Draw one Glass shape yourself and Crush glazes the other
windows too.

**AI models (Meshy, Tripo...).** Model: **AI**. Split seams are welded and
holes closed.

**CAD parts.** Model: **CAD**. Corners stay crisp, holes stay round, flat
faces stay flat. **Sharps** is on by default.

**Subdivided hard surface.** Model: **Hard Surface**. Bevels keep their rows,
flat areas become big clean triangles.

**Characters and sculpts.** Model: **Organic**, then **Quadify**. Paint
**Quad Density** for more quads on the face.

**Clothing.** Model: **Cloth**. Folds bend freely and sewn panels are
remeshed as one piece.

**Games.** Export > Settings > **Make LODs** builds the whole LOD chain, and
**Collision** adds collision shapes.

## Good to know

- **Modifiers count.** The add-on reads the mesh as the viewport shows it,
  booleans and subdivision included. The original keeps its modifiers; the
  result is a plain mesh.
- **Many objects at once.** Select them all before you press the button.
  They run side by side, one per CPU core.
- **Big model?** Gear menu > **Run in Background** keeps Blender usable
  while it works. See [Options](../panel/options.md).
- **Stop.** While it works, the button becomes **Cancel (Esc)** with a
  progress bar.
