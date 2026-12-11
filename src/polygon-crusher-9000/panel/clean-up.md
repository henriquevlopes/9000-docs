# 1. Clean Up

Fix the scan before you reduce it. This step is optional: skip it when the
model is already clean, because Crush and Quadify fix the usual problems by
themselves.

## Check Model

![Clean Up, ready to check](../assets/panel-clean.png)

Press **Check Model**. It looks the model over and shows, in colour on the
model itself, everything that would spoil a Crush or Quadify. It changes
nothing. A list under the button counts what it found:

| Colour | Problem |
|---|---|
| Red lines | Holes |
| Orange lines | Cracks |
| Pink dots | Thin gaps (two surfaces nearly touching, like an arm by the body). Shown only, never changed. |
| Purple | Loose pieces |
| Blue | Flipped faces |
| Green, see-through | Hidden faces (inside the model, nobody sees them) |
| Yellow dots | Spikes |
| Teal | Stretched faces |
| Magenta lines | Edges with 3 or more faces |
| Cyan dots | Doubled points |
| Pale yellow dots | Faces with no area |
| White dots | Loose points or edges |

While the colours show, each row of the list has a colour swatch: click it
to change that colour.

![Check found problems: Fix 1,113 Problems](../assets/panel-clean-checked.png)

The step's status turns red ("1,113 to fix") and the big button becomes
**Fix N Problems**. It makes a cleaned copy and hides the original
(**Revert** brings it back): doubled points merged, loose bits and faces with
no area dropped, small loose pieces removed, flipped faces turned, hidden
faces and spikes removed, small holes and scan cracks closed. Thin gaps are
only shown.

Or don't: "Or skip: Crush fixes them by itself." If you go to Reduce with
problems still found, a red line there reminds you ("1,113 problems found:
Clean first?"). Click it to come back.

!!! note "Mirrored by a negative scale"
    If the object has a negative scale, Check says so and offers **Apply
    Scale**, so the result's shading doesn't come out inside-out.

## Fix by hand

Under the main button sit four tools. Each one says in grey what it's for:

| Tool | For |
|---|---|
| [Cut](cut.md) | ground, windows, parts |
| [Fill](fill.md) | close holes and cuts |
| [Shape](fix-shape.md) | remove bumps, smooth, copy |
| [Texture](fix-texture.md) | stretched, smeared |

Click one and it takes over the step, like opening a menu: the title reads
**Clean Up › Cut**, for example. Its **Close** button at the bottom brings
you back. Nothing starts until you press a button inside the tool.

!!! tip "A result is selected?"
    Clean Up works on the original. With a result selected, it says "A result
    is selected: check it in Polish".
