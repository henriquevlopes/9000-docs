# Model Types

Tell the add-on what kind of model it's looking at, and it uses the method
made for that kind. You'll find **Model** right in the Simple panel, and
under **Reduce > Settings > Model > Type** in Pro.

## The seven types

| Type | Use it for | Starts at |
|---|---|---|
| **Auto** | Not sure. Each model is looked at and the method picked for it. | unchanged |
| **Scan** | 3D scans and photogrammetry: noise, cracks, holes. | 95% removed |
| **AI** | AI-generated models (Meshy, Tripo...): split seams, baked texture atlas. | 90% removed |
| **CAD** | CAD parts (STEP exports): crisp corners, long thin triangles, exact holes. | 70% removed |
| **Hard Surface** | Subdivided high poly: rounded bevels instead of crisp corners. | 75% removed |
| **Organic** | Characters, creatures and sculpts: smooth, no hard edges. | 90% removed |
| **Cloth** | Garments made of sewn panels. | 85% removed |

The starting amount is set only when you pick the type; change it freely
after.

**CAD** and **Hard Surface** are separate on purpose. CAD means crisp
corners and exact round holes. Hard Surface means a subdivided high poly
with rounded bevels.

## Auto

Auto looks at each model and picks the method by itself. It shows its guess
in grey beside the list, so you can see what it decided. Guessed wrong? Pick
the type yourself.

## What each type does

- **Scan** and **AI** repair the copy before crushing: cracks and small
  holes closed, seams welded, and spikes removed on scans. They're also
  faster than Auto, because the model doesn't have to be analysed first.
- **CAD** and **Hard Surface** show the **Sharps** toggle under Keep and keep
  hard edges in place. See [Hard Surface and Sharps](hard-surface.md).
  Hard Surface is crushed with its own method: bevels keep their rows, flat
  areas become big clean triangles, and the points stay exactly on the
  original surface. It steps aside by itself when it doesn't fit (Textures
  on, several materials, Symmetry, protected areas, keeping under 5%).
- **Organic**, **Scan** and **Cloth** keep no hard creases: on those models a
  sharp-looking edge is noise or a fold. Edges you marked Sharp yourself
  still count.
- **Cloth** lets folds bend freely and stitches sewn panels together, so
  garments keep their shape and seams stay closed.
- **CAD** and **Hard Surface** with **Quadify** try a clean grid first. See
  [Quadify](remesh.md).

Some options only show for the types they fit: **Tidy Flat Areas** and
**Flat Areas as Quads** for Auto, CAD and Hard Surface; the scan repairs of
**Clean Mesh** (Cut Floor, Remove Spikes) for Auto, Scan and AI.
