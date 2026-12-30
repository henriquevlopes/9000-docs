# Crystallizer 9000 — User Manual

*Version 1.8.3 · Blender 4.2 or newer*

Hey operator. Crystallizer 9000 cuts a plain low-poly blockout into a stylized crystal. You model a rough shape, it does the facets.

---

## 1. Install (about 30 seconds)

1. In Blender, open **Edit > Preferences > Add-ons**.
2. Click the small arrow in the top right corner and choose **Install from Disk**.
3. Pick the zip. Don't unzip it. Then turn on **Crystallizer9000** in the list if it isn't on yet.

**Check it worked:** press **N** in the 3D view. The sidebar has a **Crystallizer9000** tab.

**Updating?** Install the new zip over the old version, then restart Blender.

---

## 2. Your first crystal

1. Model a rough shape. A box that gets narrower at the top is enough.
2. Open the **Crystallizer9000** tab and click **Convert to Crystal**.
3. Switch the view to **Material Preview** to see the colour.
4. Drag the sliders, or click the button next to **Seed** for a new cut.

![Seven plain boxes, ready to convert](store/crystallizer9000/manual/blockout.png)

![The same boxes after Convert to Crystal](store/crystallizer9000/manual/crystals.png)

You can convert a whole selection at once. Each object gets its own seed, so they don't come out the same.

---

## 3. Seed and sliders

- **Seed**: the cut. The button next to it rolls a new one for every selected crystal.
- **Facets**: how many faces go around the crystal, from 3 to 12.
- **Keep Form**: how much of your blockout survives. At 1.0 the crystal is the blockout.
- **Variation**: how uneven it is. 0 is symmetrical.
- **Tip**: how pointed the top is.

With several crystals selected, a slider changes that one setting on all of them. Seed stays separate for each crystal.

---

## 4. Presets

- **Point**: the classic crystal, and the look you start with.
- **Shard**: rough and splintered.
- **Chunk**: thick, with a blunt top.

A preset only sets the sliders. Your seed, colour and cluster stay as they are.

---

## 5. Material

Choose **Teal**, **Violet**, **Amber**, **Ice** or **Rose**. All crystals of one colour share one material, called Crystal_Teal, Crystal_Violet and so on, so you can edit its nodes once for all of them.

Untick **Material** before you use a material of your own.

---

## 6. Cluster

![A cluster grown from one box](store/crystallizer9000/manual/cluster.png)

Tick **Cluster** to grow smaller shards around the main crystal. It stays one object.

- **Shards**: how many there are, counting the main one. Up to 12.
- **Fit to Original**: keeps the cluster inside the shape you modelled.

The shape of the blockout decides the look. A tall one gets a big crystal with small shards at its foot. A wide or flat one gets shards that fan out to its edges. For a full, spiky cluster on a wide shape, use 8 or more shards.

---

## 7. Advanced

- **Taper**: extra narrowing toward the top.
- **Sliver Layers**: long thin facets down the sides.
- **Angled Cuts**: breaks up long flat sides.
- **Base Cut**: slices the bottom flat, so the crystal sits on the floor.

---

## 8. Go back, or finish

![The Blockout section](store/crystallizer9000/manual/restore.png)

- **Restore Blockout** brings back the shape you modelled. Change it and convert again.
- **Finalize Crystal** leaves a normal mesh and forgets the blockout. Do this when you're done.

---

## 9. FAQ and troubleshooting

**It says Non-uniform scale.**
The object was stretched in Object Mode, so the crystal may grow in the wrong direction. Click **Apply Scale**. A crystal keeps its look and can still be edited.

**It says Modifiers on this object.**
Modifiers like Subdivision rebuild the mesh after the cuts and hide the facets. Apply or remove them first.

**The crystal is grey.**
Solid view doesn't show the material. Switch to Material Preview or Rendered.

**My sphere barely changed.**
Round shapes keep more of their surface. Lower **Keep Form**.

**A piece of my shape is gone.**
Shapes with big hollows can get cut into separate pieces. The largest one stays. Convert the parts as separate objects instead.

**Which systems did you test?**
I tested it in Blender 4.2 and 5.3 on Linux. I have not tested it on a Mac.

---

## 10. Support

Something acting weird? Message me through the store where you got it.
