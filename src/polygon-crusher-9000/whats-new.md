# What's New

Everything that changed since 2.8.0, grouped by theme, newest first. The
current version is **2.23.2**.

---

## On the frame, and back to the original (2.23.2)

- **Find Windows draws round the frame.** On my two car scans the outline now
  sits about 1 cm from the real frame (it was 3 cm off). A window with a
  mirror in front of it can still need a nudge. See [Fill](panel/fill.md).
- **Cut order no longer matters.** Glass shapes next to each other don't
  spoil one another. If a pane ends up with a gap, the panel names it.
- **Crush Again starts from the original.** With a result selected, Reduce
  and the count speak of the model you started with, not of the lighter copy.
  With an LOD selected, the whole chain is made again. See
  [Reduce](panel/reduce.md).
- **Your texture won't vanish quietly.** When Textures is off on a model that
  has one, a line above the button says so. Click it to keep them.
- **No tiny hole** after Quadify on a scan you had decimated in Blender.
- **The yellow triangle means something again.** Plain information gets the
  info icon, and **Fix Problems** counts only what it goes for.
- **Adaptive Density**'s tooltip now says it can go over the count.

## Heal leaves no outline (2.23.1)

- **Heal leaves no outline.** The healed spot carries on the tone, the
  blotches and the grain of the surface round it, so you can't see where you
  drew. Same for **Heal Brush**, for **Grain** off, and for parts split over
  the texture. See [Fix Texture](panel/fix-texture.md).

## Faster, and truer to your model (2.23.0)

- **Quadify is much faster.** Cloth, multi-part props and folded scans finish
  2 to 7 times faster, jackets and dresses 1.5 to 3 times faster.
- **The count you asked for** on far more models, with quads that sit closer
  to the original's curves. When a model can't go that low, **Details** says
  why.
- **Hard edges come from your model**: smoothing groups, Sharp marks, Smooth
  by Angle or custom normals. Quadify invents none on smooth models, and
  cylinder rims and CAD holes shade clean.
- **Small parts and thick cloth.** Bolts and braces no longer turn inside
  out, a jacket's lining stays behind the outside, and thin tails and ears
  survive low counts.
- **Crush is faster on big models.** A 9 million scan went from 78 to 22
  seconds on my laptop.
- **LOD preview.** See each level in the viewport, or let **Auto** swap them
  as you zoom. See [LODs](features/lods.md).
- **Remove Bump** takes a lamp or a bolt off a scan and closes the surface and
  texture behind it. See [Fix Shape](panel/fix-shape.md).
- **Cleaner bakes.** Normal maps up to 4K are 16-bit, flat CAD faces bake
  without faint lines, and a bake never overwrites another model's texture.
- **Fixes.** Revert brings separate objects back after Combine Elements. Cut
  Shapes can be renamed or hidden without losing edits. Quadify works on
  Windows in folders with accents. Buttons no longer stay grey after Undo.

## Cars, glass and the ground (2.22.0 to 2.22.1)

Scanned cars were the boss level. Now they're a warm-up.

- **Every window glazed** (2.22.1). Draw one Glass shape on a car and Crush
  or Quadify finds and glazes the other windows too (once: shapes you delete
  stay gone). See [Fill](panel/fill.md).
- **Find Windows** finds a car scan's windows by itself and swaps the
  scanned glass for clean panes.
- **Cut Shapes** (2.22.0). Draw an outline on the model and cut windows,
  openings or parts out of it. **Fill** closes them with **Glass**,
  **Chrome** or **Card**. **Glass Shine** tunes every window, also ones glazed
  later, and **Paint Shine** (2.22.1) turns the matt scan surface glossy.
- **Draw Shape** has its own pointer, so the line never trails the mouse.
  It stays on after each shape, ready for the next window.
- **Find Ground** also catches walls, loose bits and the cut base. See
  [Cut](panel/cut.md).
- **Tidier bake** (2.22.1). Unused material slots and old textures are
  removed, and when the cut leaves most of the texture layout empty, the bake
  goes onto a fresh, tight layout (8K map 40% empty became a full 4K).
- **Clean** is about twice as fast on big meshes.

## A new Pro panel, one step at a time (2.20.0 to 2.22.0)

The panel was rebuilt around how people actually work. See
[The Panel](panel/panel.md).

- **Simple or Pro.** A **Pro** switch in the header. Simple shows only Crush
  or Quadify, the model, the amount, what to keep and the button. Pro adds
  four steps: **Clean Up**, **Reduce**, **Polish** and **Export**, one at a
  time, with Back and Next. Nothing needs an Apply.
- **Decimate is now Crush, Remesh is now Quadify**, everywhere: tab, button
  and result.
- **One amount.** **Reduce** and the count beside it follow each other
  (Percent, Count and Budget became one control).
- **Clean Up** has **Check Model** (problems in colour on the model, then
  **Fix N Problems**) and four hand tools: [Cut](panel/cut.md),
  [Fill](panel/fill.md), [Shape](panel/fix-shape.md) and
  [Texture](panel/fix-texture.md).
- **Reduce** keeps everything else in one **Settings** fold (Model, Keep,
  Detail, Bake) whose header says what's on. After a run: **Crush Again**,
  **Revert**, then Polish or Export.
- **Polish** (2.21.0): **Find Problems** compares the result with its
  original and marks folds, points off the surface and collapsed faces;
  **Fix All** smooths just those spots, keeping topology and UVs. **Paint Fix
  Area** fixes a spot you paint.
- **Export** for Unity, Unreal, Godot, the web, Sketchfab, AR, VR or a 3D
  printer, with LODs and collision shapes (2.19.0, 2.20.0). See
  [Export](panel/export.md).
- **Show Original** at the very top swaps result and original in one click.
- **Options behind a gear** (2.20.3): Keep Original, Run in Background,
  Pre-compute, Combine Elements, My Settings.
- **Status icon** in the header (2.20.4): a clock while working, a tick when
  done, a warning sign with notes, a cross on failure. Click it for details
  and timings.
- **Removed:** Show Hard Edges (2.20.5), Preview Before Apply (2.20.3), Apply
  Now, and the Hard Edge Angle slider. Hard edges come from your Sharp marks
  and the model's creases.

## Fix the scan itself (2.22.1)

- **Fix Shape**: Remove Bump, Smooth, Flat, Hard Edge, Cylinder, Sphere or
  Box on any zone you pick; **Copy** rebuilds a damaged part from a good copy
  or the mirror side, texture included. See [Fix Shape](panel/fix-shape.md).
- **Fix Texture**: Heal, Heal Brush, Clone and Clone Brush (like Photoshop's
  healing, patch and clone tools), plus Colour, Shadows, Shine and Stretching.
  See [Fix Texture](panel/fix-texture.md).

## Quadify grows up (2.13.0 to 2.21.0)

- **Closer to ZRemesher** (2.14.x, 2.21.0). One engine, ZRemesher-style flow:
  loops follow the forms, quad sizes change where the shape changes, half as
  many poles on organic models, ears and tails as clean quad columns.
- **Adaptive Density** (2.13.0, 2.21.0): more quads on detail, fewer on flat
  areas, like ZRemesher's Adapt.
- **Flow Guides** (2.13.0): draw where the loops should run.
- **The count you ask for** (2.18.2, 2.19.8): Quadify measures its result and
  runs again when it's more than 2% off. Kits of many parts land on the count
  too.
- **Rigs and shape keys** (2.19.0, 2.20.0): Quadify keeps the rig and shape
  keys, so a character still bends with its skeleton.
- **Garments** (2.18.3, 2.19.5): sewn jackets come out closed, with only
  their real openings left open.
- **Symmetry is skipped** when the two sides don't really match (posed scans,
  wrinkled jackets), and the panel says why.
- **Pre-compute** (2.18.0, 2.19.4): see the loops and poles before you run;
  the run then starts sooner.
- **Run in Background** (2.17.0): Blender stays usable while it works.
- **Faster**: the engine starts sooner and solves faster (2.21.0).

## Crush gets tougher (2.13.0 to 2.20.2)

- **Remove Hidden Faces** and **Print Ready** (2.19.0).
- **Thin wires stay round** and small parts of kits shade smoothly (2.19.6,
  2.20.2).
- **Smoother shading on scans**, no more small holes next to a scan's open
  edge, glued parts stay closed (2.19.3).
- **Crush stops on the exact count** (2.18.2).
- **My Settings** and **Try Again / Keep** (2.15.0, 2.16.0).

---

## Older versions (2.8.0 to 2.12.20)

Kept for the record. This part uses the old names: Decimate (now Crush),
Remesh (now Quadify), Source (now Model) and Advanced (now the Pro steps).

## A new panel in four steps (2.9.3 to 2.11.24)

The panel was rebuilt to ask only what matters.

- **Source** (2.11.24) replaces the old Mode menu. Say what the model is
  (Auto, Scan, AI, CAD, Hard Surface, Organic or Cloth) and the right method is
  used, each starting at a sensible amount. See
  [Source Types](features/source-types.md).
- **Decimate and Remesh tabs** (2.11.1) replace the old Quads checkbox. The
  button below follows the tab.
- **Keep: Shading, Textures** (and **Sharps** for hard-surface sources).
  With both Shading and Textures off, you get the shape only, closed and
  ready to 3D print.
- **Everything else is under Advanced**, in four calm boxes (2.9.9): Result,
  Edges, Extra Steps and Last Crush.
- **Own sidebar tab** (2.8.1). The panel has its own **Polygon Crusher 9000**
  tab and remembers whether you left it open.
- **The Mode menu is gone** (2.9.3). UV seams follow Textures, and the Low
  Distortion and Percent preset boxes were removed. Nothing changes by itself
  any more.
- **Red warnings** (2.9.4, 2.11.7): problems show in red, and a red line tells you when
  Keep Original is off.
- **Show Hard Edges works on every model** (2.9.3), not only CAD.
- **Subdivision Cage was removed** (2.9.3). It did not work well enough.

---

## Remesh: clean quads at the count you ask for (2.9.0 to 2.12.19)

Remesh (first called Quadify) rebuilds a model as even quads. It arrived in
2.9.0 and has been improved in nearly every release since. See
[Remesh (Quads)](features/remesh.md).

- **The count is the count** (2.9.0, 2.12.3). It searches for the setting
  that lands on your number and tells you the real count. On models where the
  engine leaves tears to patch, the average miss fell from 8.6% to 2.3%.
- **Quad Density** (2.12.0, 2.12.1). Paint where you want smaller quads
  (**More Detail**) or larger quads (**Less Detail**). The total stays the
  same. See [Quad Density](features/quad-density.md).
- **Symmetry in Remesh.** One half is remeshed and mirrored, so the seam runs
  straight down the middle.
- **Rebuild Surface** (2.12.4): for triangle soups and models whose surfaces
  run through each other. The Thingiverse triangle soup that came back as 2,805
  loose pieces now comes back as one closed, all-quad piece.
- **Sharp edges steer the quads** (2.12.5). On a 5-million-triangle gun body the
  quads follow 98% of the sharp edges (it was 7%).
- **CAD parts get a clean grid** (2.11.4, 2.11.6, 2.12.8, 2.12.18, 2.12.19):
  flat faces stay flat, every hole is a closed round loop, quad loops run
  along the hard edges, and the quads on flat faces are evened out (badly
  skewed quads around holes fell from about 3 to 8% to about 1%). Auto no
  longer needs a switch, and Hard Surface tries the grid first. Very low counts
  get a coarser all-quad grid.
- **Models of many parts keep every part** (2.11.14, 2.11.15, 2.12.6, 2.12.9).
  Big parts are remeshed one by one, and small parts are simplified and paired
  into quads, so nothing vanishes. On the game weapon: all parts kept, 89%
  quads, near the asked count, no broken edges, and faster. The 1,862-part
  electric pole kit loses nothing.
- **Sewn garments** are sewn together and remeshed in one run (2.12.7). The
  denim jacket comes back in 8 pieces instead of 32.
- **Broken 3D-print models** (2.11.16 to 2.11.21): faces pointing both ways
  are turned to agree, zero-area flat plates are kept, thin walls and bars stay
  closed at low counts, and models of surfaces running through each other are
  rebuilt first. A chair that came back in shreds is now clean, in half the
  time.
- **UVs, materials, vertex colors and baking.** Remesh carries UVs and
  materials and bakes by itself when seams would crack (2.9.x to 2.11.x), and
  keeps vertex colors (2.10.1).
- **Much faster.** A 1-million-triangle sculpt went from 12 minutes to 8
  seconds, a 9-million-triangle scan from 13 minutes to about 1.5 minutes, and
  CAD parts take 2 to 4 seconds (2.11.0). Scans are 30% faster again in
  2.12.9.
- **Progress and no freezes** (2.11.8, 2.11.22). The button becomes a progress
  bar (Reading, Preparing, Remeshing, Building, Shading, Baking) and Blender
  keeps redrawing. A stuck engine is stopped.
- **It repairs damage** (2.9.2): if a remesh tears a closed model, it tries
  again with more quads. It also tells torn models apart from shattered thin
  parts, and gives the right advice for each.
- **Works on Windows, Linux and Intel Macs** (2.9.1, 2.9.2). The result after a
  Remesh is selected and active (2.11.7).

---

## Keeping hard edges: Sharps (2.12.16 to 2.12.20)

- **Sharps** (2.12.16): a toggle in Keep for Hard Surface and CAD. Hard edges,
  including corners modelled with a small bevel, stay in place and crisp after
  Decimate or Remesh. Rounded fillets stay smooth. See
  [Hard Surface and Sharps](features/hard-surface.md).
- **Remesh with Sharps** (2.12.17): small round holes come out round, not
  pinched into stars, and nothing folds.
- **Heavily bevelled models** (2.12.20): when bevels cover most of a low-poly
  model (the game weapon), they ease off so the result still follows the shape.
- **Hard Surface decimates with a better method** (2.11.25): rounded bevels
  keep their rows, flat areas become big clean triangles, and a 5-million-triangle
  gun body takes half the time.
- **Show Hard Edges** (2.9.3): see the kept edges in the viewport before you
  crush. Cyan for marked Sharp, yellow for angle edges, purple for material
  borders, red for UV seams, green for open borders. See
  Show Hard Edges (removed in 2.20.5).

---

## Scans, cracks and holes (2.11.9 to 2.12.20)

- **Fill Holes closes the cracks in scans** (2.11.10 to 2.11.13). Thin cracks
  between scan patches are zipped shut, with no visible crack lines. A noisy rock
  scan comes out closed except for its outer ground edge. Surfaces are no longer
  glued together, and seams are not capped as if they were holes.
- **Flat openings of any size are capped** (2.9.3), such as the end of a pipe.
- **Pick Floor** (2.11.9): click a point on the model to set where **Cut Floor**
  cuts. A blue plane follows the mouse. See
  [Clean Up](panel/clean-up.md).
- **Scans keep their shading and fine detail** (2.12.20). Before, Fill Holes
  could scramble the shading, and fine detail could flatten. Scans also stop
  wasting triangles on texture-atlas seams.
- **Scan and AI sources** switch on the repairs by themselves (2.11.24) and are
  10 to 40% faster than Auto.
- **Rocks no longer tear in Remesh** (2.11.15).

---

## Cloth (2.11.15 to 2.12.20)

- **Folds are no longer stiff** (2.12.20). On soft cloth (the goose puffer) the
  shape error is less than half of before.
- **Thick cloth lands on the count you ask for** (2.12.20): 50,000 asked gave
  58,700, now 50,100, with no dark patches.
- **Denim-style garments** remesh cleanly, and dark shading flips on cloth are
  fixed (2.11.15).

---

## Textures and baking (2.9.x to 2.11.x)

- **Undo Bake** takes a bake back off an object: the old materials return and
  the baked images are deleted. See [Bake Maps and Auto UVs](features/bake-maps.md).
- **Bake Into Kept UVs** for Remesh.
- **No more black textures from missing image files** (2.10.1): a material
  whose image can't be found is left as it is.
- **Crush with textures no longer turns poles into spikes** (2.11.15), when a
  model's UVs are cut into many tiny islands.

---

## Shading and quality of Decimate (2.8.2 to 2.12.20)

- **Every test model is as good as or better than 2.8.0** (2.12.20): checked on 16
  models, whole and close up, with textures.
- **No more streaks or cracks on CAD** (2.8.2). Thin triangles around holes no
  longer flip over or pick up the hole wall's shading.
- **No stray Sharp edges** (2.11.2, 2.11.3): the Sharp edges on the result are the
  real hard edges, and shading matches the original exactly.
- **Crush no longer glues surfaces together** (2.11.12).
- **No more light teeth on low cylinders** (2.10.0).
- **Models with faces pointing both ways** keep clean shading (2.11.19).
- **Zero-area triangles no longer tear rims** (2.11.16).

---

## Speed and big models (2.9.6 to 2.11.22)

- **One fast Crush method** (2.10.0): up to a third faster on big meshes (a
  9-million-triangle scan: 42 s to 28 s). The old Fast Crush checkbox is gone
  because it is always on.
- **Big meshes no longer freeze at 99%** (2.11.x), and the slow preparation steps
  run in small pieces so the progress bar keeps moving (2.11.22).
- **Cancel**: the Crush button becomes **Cancel** while it runs. Esc still
  works.
- **Selection stays tidy**: after a Remesh the new mesh is selected.

---

## Platforms (2.8.3 to 2.9.2)

- **Intel Macs work** (2.8.3 for Decimate, 2.9.1 for Remesh).
- **Linux** gets the quad engine (2.9.2).
- The Windows quad engine ships in the current build.

---

## Retired

- **Mode menu** (Auto, Scan, Sculpt, Hard Surface, Custom): replaced by Source.
- **Percent presets** and saved presets.
- **Low Distortion, UV Seams and Preserve checkboxes**: now automatic.
- **Fast Crush checkbox**: always on.
- **Subdivision Cage.**
- **Quadify options** (Size by Edge Length, Follow Selected Edges, Mirror, Cloth
  Panels, Show Lines, Auto Creases, Best Quality, Detail Density, Smoothing,
  Retry, CAD Model): Remesh does these by itself now.
- **Hard Surface Preservation checkboxes** (Borders, Materials, Sharp Edges):
  now automatic, with **Sharps** and **Hard Edge Angle** for control.
