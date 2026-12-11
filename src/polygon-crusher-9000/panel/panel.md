# The Panel

A quick tour of the dashboard: the header, the step tabs, and the bits that
pop up only when they have something to say.

## The header

![The Pro panel on the Clean Up step](../assets/panel-clean.png)

From left to right:

- **Status icon.** Empty until a run. Then a clock while it works, a tick
  when it's done, a warning sign when there are notes, a cross if it failed.
  Click it to read what happened and how long each part took.
- **Pro.** Off: the Simple panel (Crush or Quadify, amount, keep, go). On:
  the four steps.
- **Gear.** The [Options](options.md): Keep Original, Run in Background,
  Pre-compute, Combine Elements and My Settings.

## The steps (Pro)

**Clean**, **Reduce**, **Polish** and **Export** sit in a row of tabs. Click
any tab to jump there. Only one step shows at a time.

- A **tick** on a tab means that step is done: the model was checked clean,
  a result exists, files were written.
- **Polish** is greyed out until a Crush or Quadify result is selected.
- **Back** and **Next** at the bottom move between steps. Moving never undoes
  anything, and nothing needs an Apply: Crush and Quadify clean and cut by
  themselves, and the original is always kept.

Each step starts the same way: its name, a coloured status on the right (red
for something to fix, a tick for all good, grey for just information), one
grey line on what the step is for, and the selected model with its
triangle count.

| Step | What it's for |
|---|---|
| [Clean Up](clean-up.md) | Find and fix problems in the model before reducing it. Optional. |
| [Reduce](reduce.md) | Crush (fewer triangles) or Quadify (clean quads). The original is kept. |
| [Polish](polish.md) | Look the result over and fix what the reduce step got wrong. Optional. |
| [Export](export.md) | Save the results as files for a game, the web or a printer. |

## Things that show up when needed

- **Show Original / Show Result.** At the very top whenever the selected
  object has a result (or is one). One click swaps the two in the viewport,
  and it stays under the mouse so you can flick back and forth. See
  [Compare and Revert](../features/revert.md).
- **Glass Shine and Paint Shine.** When the model has glass windows, a
  **Glass Shine** slider sits at the top: low is a dull, blurry sheen, high a
  sharp reflection. Every window follows. On a result, **Paint Shine** turns
  the matt scan surface glossy, up to car paint. See [Fill](fill.md).
- **A selected Cut Shape** takes over the panel with its own settings and a
  **Done** button back to the model. See [Cut](cut.md#cut-shapes).
- **A progress bar** at the top while a long cut step runs, and in place of
  the main button while Crush or Quadify works.

## Narrow sidebar?

The panel fits itself to the sidebar width. Squeeze it and the tabs show
numbers instead of names, and long names are cut in the middle so the
triangle count always stays readable. Drag the sidebar's edge to get the
names back.
