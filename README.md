# 9000-docs

Manuals for the 9000 add-ons, live at https://henriquevlopes.github.io/9000-docs/.

- Edit the text in `src/<addon>-docs.md` (plain Markdown, one `## N. Title` per section).
- Rebuild the pages: `python tools/build.py .` (needs `pip install markdown pymdown-extensions`).
- The side panel groups (which sections go under which heading) are set in `PAGES` at the top of `tools/build.py`.
- Look: `tools/style.css`; side panel highlight: `tools/nav.js`. Both are inlined into each page.
