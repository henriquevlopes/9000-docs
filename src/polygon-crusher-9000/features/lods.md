# LODs

Turn on **Make LODs** and Crush builds a full LOD chain in one click, ready
for Unreal and Unity.

---

## How to use it

1. Select the object.
2. Go to **Export > Settings > Extras** and turn on **Make LODs**.
3. Set **Levels** (1 to 8, default 3).
4. Set **Ratio** (5% to 95%, default 50%).
5. Back in **Reduce**, the amount line now shows the chain and the button
   reads **Crush LODs**. Press it.

Or just export: **Export N Files** makes the LODs of every result that has
none yet (a Crush of each), so Quadify results get a chain too.

Each level keeps **Ratio** of the previous level's triangles. With the default
50% ratio and three levels, the chain is:

| Level | Triangles kept |
|-------|----------------|
| LOD0 | 100% (the original) |
| LOD1 | 50% |
| LOD2 | 25% |
| LOD3 | 12.5% |

When an object is active, the panel shows the smallest level's triangle
count under Levels and Ratio, and Reduce shows the whole chain. A level never has fewer than 4
triangles.

---

## What you get

- Objects named `<name>_LOD1`, `<name>_LOD2` and so on.
- They go in a collection named `<name>_LODs`, inside the **Crushed**
  collection.
- The original stays as **LOD0**. It is not hidden and not deleted.
- Every level is crushed from the **original**, not from the level before it.
  This gives each level the best surface for its triangle count.

## What changes while LODs is on

- Reduce shows "LODs: 3 levels, 50% each" instead of the amount. LODs use
  their own Ratio.
- **Keep Original** is hidden. LODs always keep the original.
- Each object gets its own chain.

The Keep settings, Protect and Clean Mesh still apply to every level.
On export, FBX puts all levels in one file and GLB writes one file per
level.

## See each level

After Crush LODs, a **LOD** row appears at the top of the panel, with one
button per level (0 is the original).

- Click a level to see only that one. Click it again to see them all.
- **Auto** swaps the level as you zoom in and out, like a game engine does.
- A label under the model says which level you're looking at and its triangle
  count.

Hiding levels this way changes nothing in the export: every level is still
written.

## Make the chain again

Select any level and press **Crush LODs Again**. The whole chain is made
again from the original.

## Revert

**Revert** works on LODs. Select an LOD object and click Revert to delete it.
See [Compare and Revert](revert.md).

---

## Limits

- The lowest levels of a hard-surface chain are where kept edges give way
  and small pieces go. Check them. See [Limits](../limits.md).
