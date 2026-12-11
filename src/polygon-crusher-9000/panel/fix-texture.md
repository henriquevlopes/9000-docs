# Fix Texture

Repair stretched, smeared or shadowed scan colours, right on the model's
own texture. Open it from **Clean Up > Texture**. The buttons light up once
the model has an image texture.

![Clean Up › Texture](../assets/panel-tool-texture.png)

## Heal and clone

| Button | How | Like... |
|---|---|---|
| **Heal** | Draw a loop round a bad spot (hold the left mouse button). When you let go it is filled with texture from round it. Only faces you can see are touched. | Photoshop's Healing Brush, lasso style |
| **Heal Brush** | Paint over the spot. When you let go, it's filled from round it. <kbd>[</kbd> and <kbd>]</kbd> or <kbd>Ctrl</kbd> + wheel change the size. | the Healing Brush |
| **Clone** | Pick the bad zone, then click a good part. <kbd>Ctrl</kbd> + wheel turns the copy. The edge is blended. | the Patch tool |
| **Clone Brush** | <kbd>Ctrl</kbd> + click the good part, then paint over the bad one. | the Clone Stamp |
| **Heal Selected** | In Edit Mode: fills the texture under the selected faces. Good for stains, labels, reflections. | |

**Grain** on (default): the filled zone gets the grain and detail of the
texture round it. Off: smooth colour only.

## Fix the light

- **Colour** brings a zone's colour to the texture round it. With the list
  beside Grain set to **Picked Spot**, it matches a spot you click instead of
  **Around It**.
- **Shadows** lightens a shadow baked into the texture to the brightness
  round it.
- **Shine** takes white reflections and shine spots out.
- **Stretching** finds, by itself, where the texture is stretched or
  smeared (collapsed UVs, corners no camera saw) and fills those zones from
  round them. Untouched pixels stay exactly as they were.

## Undo

<kbd>Ctrl</kbd>+<kbd>Z</kbd> undoes the last fix, also after the tool has
ended. **Undo All** puts the texture back as it was before any fix.
<kbd>Enter</kbd>, <kbd>Esc</kbd> or a right-click ends a tool.

!!! tip "Texture fixes work on the original scan"
    Fix the texture before you Crush. The result's bake then picks up the
    clean texture. **Bake > Fix Stretched Texture** does the Stretching fix
    during the bake.
