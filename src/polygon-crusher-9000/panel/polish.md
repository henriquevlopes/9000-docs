# 3. Polish

Optional: fix the spots the reduce step got wrong. The **Polish** tab lights
up once a Crush or Quadify result is selected.

![The Polish step](../assets/panel-polish.png)

## The result box

At the top, while the last run's result is selected: **Asked · Got**, then
two buttons:

- **Keep** deletes the hidden original, so the scene holds only the new
  mesh. <kbd>Ctrl</kbd>+<kbd>Z</kbd> brings it back.
- **Try Again** brings the original back and runs again with the current
  settings. Change the amount or a setting first.

With several results, both act on all the selected ones (their count is on
the button), and a small arrow selects all results of the run.

## Find Problems

Press **Find Problems**. It compares the result with its original and shows
in colour on the model what went wrong. It changes nothing.

| Colour | Problem |
|---|---|
| Red | Folds: faces turned over |
| Orange dots | Points off the surface |
| Yellow | Collapsed faces |

Found some? The big button becomes **Fix N Problems** (Fix All). Around each
problem only, it smooths the points along the surface and puts them back on
the original. Points move, nothing is added or removed, so quads and UVs
stay. A spot that would come out worse is left as it was, and a baked result
is baked again. **Show / Hide Problems** toggles the colours.

## Paint a fix

Seen a spot that's wrong and Find Problems missed it? Paint it.

1. **Paint Fix Area** opens Weight Paint. Paint red where it needs fixing.
   (In Edit Mode, **Add Selection** marks selected faces instead.)
2. **Done**, then **Fix Painted Area**. The painted points are smoothed
   along the surface and put back on the original, as strongly as the
   paint. Unpainted points never move.

The **X** beside it clears the paint.

## Check

The same **Check** as in Clean Up, on the result: holes, spikes, flipped
faces and the rest, in colour.

!!! note "Needs the original"
    Polish compares with the original, so it needs **Keep Original** on (in
    the gear menu) when you crush. Without it the panel says so.
