# Options

The gear in the panel header opens the options. They hold for every step.

| Option | What it does |
|---|---|
| **Keep Original** | On (default): the original is hidden, not deleted, so you can compare, Polish and Revert. Off: Crush deletes the original, Quadify leaves it but forgets it, and Revert can't bring it back. The panel warns in red. |
| **Run in Background** | Crush and Quadify run in a second, hidden Blender, so this one stays usable: orbit, select, keep working. Takes a few seconds longer to start, so it pays off on big models. <kbd>Esc</kbd> still cancels. |
| **Pre-compute (faster re-runs)** | Works out what Crush will make and shows it in the viewport, kept up to date as you edit. Quadify: the quad loops (one colour per direction) and the poles (blue where 3 edges meet, red where 5 do). Crush: red where the result keeps more detail, blue where less. The real run then reuses that work and finishes sooner. Same result either way. |
| **Combine Elements** | With two or more meshes selected: join them, weld where they touch, and crush the lot once into a single object. |
| **My Settings** | **Save As...** stores every current setting under a name. Pick it later and **Load** it back, in any file. The bin forgets it. Nothing loads by itself. |
