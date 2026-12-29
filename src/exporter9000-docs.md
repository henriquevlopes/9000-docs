# Exporter9000 — User Manual

*Version 1.0.2 · Adobe Substance 3D Painter 12.x*

Hello, operator. Exporter9000 is for projects with many skins: weapon variants, colour versions, team colours. Keep each one as a layer folder in a single Painter project, press **Export all**, and every variant lands in your export folder with the right name.

![Exporting every variant with one click](store/exporter9000/manual/export_all.gif)

---

## 1. Install (about 30 seconds)

1. Close Painter.
2. Unzip and copy the **Exporter9000** folder into:
    - Windows: `Documents\Adobe\Adobe Substance 3D Painter\python\plugins\`
    - macOS: `~/Documents/Adobe/Adobe Substance 3D Painter/python/plugins/` (not tested yet)
3. Start Painter and open the panel with its button in the **9000** toolbar, or with **Window > Views > Exporter 9000**.

**No button?** Open the **Python** menu and tick **Exporter9000**.

**Updating?** Close Painter and replace the old folder with the new one. Your settings stay, because they live inside each project. If you had removed a variant with 1.0.0, untick its folder once by hand in the other variants.

---

## 2. Quick start

1. In Painter's Layers panel, put each variant's layers in a folder called **Base**, **V1**, **V2** and so on. Do it in every texture set that changes.
2. In the panel, press the **round arrows** (top right). Folders with those names are linked to their variant.
3. Select **Base** and choose the export folder and preset.
4. Press **Export all**.

For each variant, the plugin shows its folders, adds the suffix to the names (`Body_V1`) and exports. When it's done, layers and names go back to how you had them.

---

## 3. The variants list

The list is on the left of the panel.

- **+ / −**: add a variant, or remove the selected one. Base always stays, because it holds the settings.
- **Tick box**: is this variant part of Export all?
- **Double-click**: rename it.
- **Drag**: change the order.

![The panel with Base selected](store/exporter9000/manual/base.png)

---

## 4. Folders

Under the settings you see every texture set with its layer folders. Select a variant on the left, then tick the folders that belong to it.

- **Ticked**: the folder is shown when this variant is exported.
- **Unticked**: it's hidden for this variant only, with everything inside it.
- **A dash in the box**: the folder is shown, but some of the folders inside it are hidden.

Want just one folder from inside a hidden one? Tick it. The folders around it come back too, because Painter can't show a folder inside a hidden one. The others inside stay hidden.

A folder that is ticked in every variant is shared. That's the place for things all skins have in common, like dirt or edge wear. Layers outside folders are always shared.

![Folders for V1: its own folder and the shared ones are ticked](store/exporter9000/manual/folders.png)

Each texture set row also has:

- **Name**: click it to give the texture set another name in the exported files.
- **Export**: untick it to leave that texture set out.
- **Size**: its own export size. Default uses the variant's size.

---

## 5. Settings

Set these once on **Base** and every variant follows.

- **Suffix**: what is added to texture set and file names. `_V1` by default, or anything you like (`_Gold`).
- **Folder**: where the files go.
- **Preset**: any of Painter's export presets, yours included.
- **Format**: png, tga, tiff, exr, jpeg or psd, with the bit depth next to it.
- **Size**: the texture set's own size, or a fixed one.
- **Files**: the variant in the file name (`Body_V1_BaseColor.png`), or one folder per variant (`V1/Body_BaseColor.png`).
- **Shared maps**: maps that look the same in every variant, such as Normal or AO. Tick them and they're exported once, without a variant in the name.

### A variant with its own settings
Select **V1** and each row gets a tick box. Tick a row to give V1 its own value there. Unticked rows keep following Base. The suffix is always per variant.

![V1 with its own Format and Size, the rest follows Base](store/exporter9000/manual/own_rows.png)

### Several at once
In Preset, Format and Size you can tick more than one box. Each combination gets its own subfolder. Handy for a 4K set and a 1K set in the same run.

---

## 6. Export

- **Export**: only the variant selected in the list.
- **Export all**: every ticked variant, one after the other.
- **Stop**: takes the place of Export all while it runs. It finishes the current variant, then stops.
- **Folder button**: appears when the export ends and opens the export folder.

If the files already exist, you get one question for the whole export: **Overwrite**, **Numbered copies** (adds _2, _3 to the new files) or **Cancel**.

---

## 7. See a variant in the viewport

Press the **eye** button at the top right. From then on, selecting a variant shows it on your model. Press the eye again and your layers go back to how they were.

It's off by default, because on a heavy project Painter needs a moment to redraw each variant.

---

## 8. Good to know

- **Settings travel with the project.** They're saved inside your .spp. A teammate without the plugin opens the file as normal.
- **New folders link themselves.** Make a folder later, call it V2, and it joins V2.
- **Names count.** `V1`, `v1 red` and `V1_Gold` all go to V1. `Base Metal` is not taken for Base.
- **A removed variant leaves its folder alone.** The folder stays in your project, unticked everywhere.

---

## 9. FAQ and troubleshooting

**The panel says "No folders".**  
That texture set has no layer folders yet. Put each variant's layers in a folder called Base, V1, V2...

**It says two variants have the same suffix.**  
Their files would overwrite each other. Give one of them another suffix, or set Files to one folder per variant.

**It says a preset is not on this computer.**  
The project uses an export preset you don't have. Pick another one, or add that preset to Painter.

**A shared layer is missing from one variant.**  
Select that variant and check the folder is ticked.

**Does it change my project?**  
Your layers and texture set names go back to how you had them after each export. Only the panel's settings are saved in the project.

**Which Painter versions?**  
Tested on Substance 3D Painter 12.2 on Windows. macOS is not tested yet.

---

## 10. Support

Something exported wrong? Send me a message through Gumroad and I'll help. For a bug, please attach Painter's log file:

`%LOCALAPPDATA%\Adobe\Adobe Substance 3D Painter\log.txt`

Now go make a coffee. 🟧

*Adobe and Substance 3D Painter are trademarks of Adobe Inc. Exporter9000 is an independent plugin, not made by or affiliated with Adobe.*
