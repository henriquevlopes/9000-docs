# Lag Hunter 9000 — User Manual

*Version 1.0.1 · Free · Adobe Substance 3D Painter 12.2*

Hey operator. Does Painter freeze when you move the mouse over the model in a big project? That's a tiny hint bar causing trouble, and Lag Hunter 9000 hides it. That's the whole plugin.

---

## 1. Install (about 30 seconds)

1. Close Painter.
2. Unzip and copy the **LagHunter9000** folder into:
    - Windows: `Documents\Adobe\Adobe Substance 3D Painter\python\plugins\`
    - macOS: `~/Documents/Adobe/Adobe Substance 3D Painter/python/plugins/` (not tested yet)
3. Start Painter, open the **Python** menu and tick **LagHunter9000**.

Used my old `viewport_hint_off.py` script? You can delete it from `python\startup\`. The plugin does the same job and switches the old one off.

---

## 2. Turn it on and off

The **Python** menu is the switch. There's no window and nothing to set up.

- **Ticked**: the hint bar is hidden and hovering is smooth.
- **Unticked**: Painter is back to normal, hint bar included.

Ticking works right away, and Painter remembers your choice. If the hint bar doesn't show up again after unticking, restart Painter and it will.

![LagHunter9000 ticked in the Python menu](store/laghunter9000/manual/python_menu.png)

---

## 3. What's going on

At the bottom left of the 3D viewport there's a small hint bar that tells you what the mouse does. While you hover, it keeps changing size. In a project with a big layer stack, each change makes Painter redraw its whole window, and each redraw freezes it for a moment.

![The hint bar, bottom left of the 3D viewport](store/laghunter9000/manual/hint_bar.png)

I moved the mouse over the model for 10 seconds and counted the freezes:

- **Big project, plugin off**: 7.1 seconds frozen, 60 freezes.
- **Big project, plugin on**: none.
- **Small project, on or off**: none.

Measured on Painter 12.2 and Windows 11, in a project with about 1,800 layers and effects.

---

## 4. FAQ and troubleshooting

**Does it change my projects?**  
No. It only hides that hint bar. Your projects, settings and shelf stay as they are.

**I ticked it and see no difference.**  
In small projects there's no lag to remove. If a big project still stutters while you hover, something else is slowing it down. Send me a message and tell me about it.

**Will I need it forever?**  
I hope not. It's a workaround until Adobe fixes this in Painter. When an update does, untick it and carry on.

**It isn't in the Python menu.**  
Check the folder is called `LagHunter9000` and sits directly inside `python/plugins/`, not inside another folder. Then restart Painter.

---

## 5. Uninstall

Close Painter and delete the **LagHunter9000** folder from `python\plugins\`.

---

## 6. Support

Still laggy? Send me a message through Gumroad.

Happy hovering. 🟧

*Adobe and Substance 3D Painter are trademarks of Adobe Inc. Lag Hunter 9000 is an independent plugin, not made by or affiliated with Adobe.*
