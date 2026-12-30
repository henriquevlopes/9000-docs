# Light9000 — User Manual

*Version 0.9.0 · Adobe Substance 3D Painter 12.x*

Hello, operator. Light9000 puts lights on your model and paints them straight into the texture. Click where you want a light, drag it until it looks right, done. Good for stylised characters, hand-painted looks, neon signs and anything that should look lit before it reaches the engine.

![Click the model to place a light, then drag it](store/light9000/manual/place.gif)

---

## 1. Install (about 30 seconds)

1. Close Painter.
2. Unzip and copy the **Light9000** folder into:
    - Windows: `Documents\Adobe\Adobe Substance 3D Painter\python\plugins\`
    - macOS: `~/Documents/Adobe/Adobe Substance 3D Painter/python/plugins/` (not tested yet)
3. Start Painter. The bulb button is in the **9000** toolbar, next to Painter's own tools.

**No button?** Open the **Python** menu and tick **Light9000**.

---

## 2. Your first light

1. Press the **bulb** button. With no lights yet, **Point** is already picked in the top bar.
2. Click the model. The light lands there.
3. Drag it to move it. Hover it for its colour and strength.
4. Want another one? Pick a type in the top bar and click again.

After a light is placed, clicks only select, so you can't drop lights by accident. A line in Painter's window always says what your next click does.

**Right-click** or **Esc** leaves the tool.

---

## 3. The four lights

![The types in Painter's top bar, with the options of the selected light](store/light9000/manual/topbar.png)

- **Point**: shines all round. Click where you want it.
- **Spot**: a cone. Click, or drag from the light to where it shines.
- **Sun**: one direction, everywhere. Click, or drag the way the light travels.
- **Box**: drag from one end to the other. Long and thin makes an LED strip.

---

## 4. Move, aim and stretch

![Aiming a spot and opening its cone](store/light9000/manual/aim.gif)

- **Move**: drag the light's dot. Hold **Ctrl** to slide it over the surface.
- **Aim**: drag the small dot at the end of the line, or a coloured ring to turn the light.
- **Reach**: drag the diamond on the dashed circle.
- **Cone** (spot): drag the edge of the cone.
- **Size** (box): drag one of the squares.

![Pulling a box light into an LED strip](store/light9000/manual/strip.gif)

---

## 5. Colour and strength

Hover a light and its round buttons show up: colour, strength, softness (spot), show or hide, duplicate, delete.

![The mouse wheel over the strength button](store/light9000/manual/strength.gif)

- **Colour** opens Painter's own colour picker.
- **Strength**: roll the mouse wheel over the light or its button. Hold **Shift** for small steps.
- The top bar has the same options as numbers you can type.

Every change is one **Ctrl+Z**.

---

## 6. Colour or mask

Where the light goes depends on what you select in the Layers panel.

- **A layer**: the light colours everything below it.
- **A layer's mask**: the light turns the mask white where it falls. Use it to drive roughness, emissive or any other channel.

One Light9000 layer holds up to 8 lights. It lights one texture set: copy the layer to the other sets and the same lights hit them too.

---

## 7. The Lights window

Every light of the texture set in one list. Click a light to select it, double-click to rename it, use the eye to hide it.

![The Lights window](store/light9000/manual/lights_window.png)

---

## 8. The look of the whole layer

Select the Light9000 filter on the layer and open Painter's **Properties** panel.

- **Toon steps**: cuts the light into flat cartoon steps.
- **Shadow color**: tints the dark side.
- **Edge color**: tints the thin line between light and shadow. Raise **Edge width** to see it.
- **Sky and ground**: the soft light where no lamp reaches.
- **Rim**: a glow on the outline, with its own direction.
- **Detail strength**: how much the light follows your baked normal detail.

---

## 9. Good to know

- **No bake needed.** With a baked World space normal map, the lights also pick up the fine surface detail.
- **No cast shadows.** A light brightens the side of the model that faces it, and fades with distance.
- **The first colour takes a moment.** Painter needs a few seconds to open the picker the first time in a session. After that it's quick.

---

## 10. FAQ and troubleshooting

**I click and nothing happens.**  
No type is picked, so clicks only select. Pick Point, Spot, Sun or Box in the top bar first.

**I can't see my lights any more.**  
The tool shows the lights of the layer or mask you have selected. Select the Light9000 layer, or click the light in the Lights window.

**Do my exported textures need the plugin?**  
No. The light is painted into the texture, so it goes with it to any engine or renderer.

**Which Painter versions?**  
Tested on Substance 3D Painter 12.2 on Windows. macOS is not tested yet.

---

## 11. Support

A light misbehaving? Send me a message through Gumroad and I'll help. For a bug, please attach Painter's log file:

`%LOCALAPPDATA%\Adobe\Adobe Substance 3D Painter\log.txt`

Lights on. 🟧

*Adobe and Substance 3D Painter are trademarks of Adobe Inc. Light9000 is an independent plugin, not made by or affiliated with Adobe.*
