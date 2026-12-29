# 2. Reduce

Make a lighter copy. The original is always kept.

![The Reduce step](../assets/panel-reduce.png)

## Crush or Quadify

- **Crush**: fewer triangles. The surface stays where it was, with its
  shading, textures and hard edges. Best for games and exact counts.
- **Quadify**: clean, even quads, built from scratch. Best when you'll keep
  editing, sculpting, subdividing or rigging. See [Quadify](../features/remesh.md).

## How much

**Reduce** and the count beside it are one setting seen two ways. Drag
**Reduce** (90% means nine triangles out of ten go) and the count follows;
type a count and Reduce follows. The count is for all selected objects
together, in triangles for Crush and in quads for Quadify. Every selected
object loses the same share.

What you ask for is what you get: Crush stops on the exact triangle count,
Quadify lands within a few percent and then tells you the real count. A few
models end up to about half a percent off in Crush, and some settings can
stop it above the target (a big Protect area, many kept edges). The result
always shows the real count. See [Limits](../limits.md).

With **Make LODs** on (in Export), the amount line shows the LOD chain
instead, and the button reads **Crush LODs**. See [LODs](../features/lods.md).

## Settings

One fold holds everything else. Closed, its header still says what's on
("Auto · Shading", or "Scan +2" when it runs out of room).

![Reduce › Settings, open, for Crush](../assets/panel-reduce-settings.png)

### Model

**Type**: what kind of model this is, so the right method is used. On
**Auto** the panel shows in grey what it took the model for. See
[Model Types](../features/source-types.md).

### Keep

| Toggle | What it keeps |
|---|---|
| **Shading** | The smooth shading of the original, so the result isn't faceted. Leave it on. |
| **Textures** | The UV layout, so the textures still fit. Only shown when the model has UVs. |
| **Sharps** | Hard Surface and CAD: hard edges stay put and crisp, even small bevels. See [Hard Surface and Sharps](../features/hard-surface.md). |
| **Symmetry** | Both halves reduced the same way, with a clean centre line. Uses the object's Mirror modifier if it has one, otherwise the **Axis** you pick (X, Y or Z, through the origin). |

Switch **Shading** and **Textures** both off and you get the shape only:
closed and ready to print ("Shape only: closed, ready to print").

### Detail

Each option's tooltip starts with when to turn it on.

**For Crush:**

| Option | Turn it on when... |
|---|---|
| **Clean Mesh** | scans or AI models have holes, spikes or bad faces. Repairs the copy first. Its own settings: **Small Pieces** (drop loose bits under this share), and for scans **Cut Floor** (with a picker to click the floor height), **Remove Spikes**, **Fill Holes** with a **Size**. |
| **Remove Hidden Faces** | the model is built from parts that hide faces inside. Deletes faces nobody can see from outside. The inside of cups and holes stays. |
| **Tidy Flat Areas** | flat areas show long, thin triangles. Flips them into even ones without moving a point (Auto, CAD, Hard Surface). |
| **Flat Areas as Quads** | you'll keep editing a hard-surface model. Merges each flat area into one face and pairs the rest into quads. Leave off for games (Auto, CAD, Hard Surface). |
| **Protect Areas** | a part must keep its detail: a face, text, a logo. See [Protect Areas](../features/protect.md). |

**For Quadify:**

![Reduce › Settings, open, for Quadify](../assets/panel-reduce-quadify-settings.png)

| Option | Turn it on when... |
|---|---|
| **Rebuild Surface** | the model is broken: triangle soup, holes, loose bits, sheets running through each other. A new closed skin is built first (slower; details finer than it, and your Sharp marks, are lost). |
| **Remove Hidden Faces** | as for Crush. |
| **Adaptive Density** | you want more quads on curved and detailed areas (toes, fingers, face) and fewer on flat ones. **Strength** 1 (mild) to 5 (strongest). Like ZRemesher's Adaptive Size, it keeps the small quads details need, so you can get more than you asked for. |
| **Paint Quad Density** | you want to paint where quads get smaller or larger. See [Quad Density](../features/quad-density.md). |
| **Flow Guides** | you want quad loops to run along lines you draw. **Draw**, then **Done**; the bin clears them. See [Quad Density and Flow Guides](../features/quad-density.md#flow-guides). |

### Bake

Press **Normal Map**, **Base Color**, or both. None pressed, no bake. Then
the map size, the normal style (OpenGL or DirectX) and where the maps go.
**Undo Bake** takes a bake back off. See [Bake Maps](../features/bake-maps.md).

## Go

Press **Crush** (or **Quadify**). It cleans, cuts and reduces in one go: the
parts marked in [Cut](cut.md) are left out and the windows glazed, by
itself. While it works, the button becomes **Cancel (Esc)** with a progress
bar.

If **Textures** is off on a model that has one, a line above the button asks
"Textures are off: keep them?". Click it to switch Textures on.

## The result

![Reduce with a result](../assets/panel-reduce-result.png)

When it's done, Reduce shows what came out:

- **Asked 6,298 · Got 6,298**, plus the run's main note, if any. "N more
  notes..." or "Details..." opens the full report.
- **Settings changed: Crush Again**, if you changed something since.
- **Crush Again** (or **Quadify Again**, **Crush LODs Again**) replaces this
  result with a new run at the current settings. It starts from the original,
  so Reduce and the count are about the original too: 90% means 90% off the
  model you started with. **Revert** deletes it and brings the original back.
- Happy with it? Go to **Polish** (optional) or straight to **Export**.

Quadify on a fresh Quadify result asks first whether to remesh the original
again (default) or this result.
