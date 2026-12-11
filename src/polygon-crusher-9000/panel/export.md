# 4. Export

Save the results as files for a game, the web or a printer.

![The Export step, Settings open](../assets/panel-export-settings.png)

## For

Pick where the model is going. It sets the file type, axes and scale, the
triangle count and the texture size for you. Every value stays editable.

| For | Sets |
|---|---|
| **Custom** | Your own numbers. Nothing is changed. |
| **Unity** | FBX, Y up, tangents, embedded maps. 50k triangles, 2K maps. |
| **Unreal** | FBX, Z up, centimetres, tangents, embedded maps, DirectX normals. 60k triangles, 4K. |
| **Godot** | GLB with tangents. 30k triangles, 2K. |
| **Web (three.js)** | GLB, Draco compressed when Blender has it. 50k triangles, 2K. |
| **Sketchfab** | GLB with maps inside. 60k triangles, 4K. |
| **3D Print** | STL in millimetres, Print Ready on. 500k triangles, no maps. |
| **Mobile AR** | 50k triangles, 2K maps. |
| **VR (Quest)** | 30k triangles, 1K maps. |
| **Game Prop** | Seen at mid distance: 25k triangles, 1K maps. |
| **Game Hero** | Seen up close (main character, vehicle): 80k triangles, 4K. |
| **Game Background** | Far away: 7.5k triangles, 512 maps. |

**Folder**: where the files go, one per object, named after it. It's
remembered for next time.

## Settings

Closed, its header says what's on ("GLB", "FBX · 3 LODs"...).

**File**

- **GLB** (web, AR, most engines; one file per LOD), **FBX** (Unreal and
  Unity; all LODs in one file) or **STL** (3D printing, in millimetres).
- **Collision** (GLB and FBX): also export simple collision shapes. Pick the
  **Shape**: **Box** (fastest), **Convex** (a dent-free shrink-wrap, fits most
  props) or **Exact** (the model's own triangles, for things that never
  move). For Godot GLB, pick the **Body**: Static or Rigid. Shapes you made
  yourself (`UCX_Name`, `UBX_Name`, `Name-colonly`) are used instead of new
  ones.

**Extras**

- **Make LODs**: a chain of lighter copies, named `_LOD0`, `_LOD1`... for
  Unreal and Unity. Set **Levels** and **Ratio**; the panel shows the smallest
  one's count. With Quadify results, the LODs are made at export, as a Crush
  of each result. See [LODs](../features/lods.md).
- **Print Ready**: one closed, outward-facing solid for 3D printing: welded,
  floaters dropped, holes closed, inner shells removed. **Min Wall (mm)** warns
  about walls thinner than that (0.8 mm by default).
- **Export Selected Only (N)**: export just the selected results to a file
  you choose.

## Export N Files

The big button exports every kept result in the scene. With Make LODs on,
results without LODs get them first. Afterwards a line says what was written,
with **Open Folder** and a list of every file and its triangles.

UVs, materials, baked maps and vertex colours go along. FBX export adds no
extra end bones to rigged models.
