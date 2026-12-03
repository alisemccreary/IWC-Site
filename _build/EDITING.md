# How to edit this site

You need Python 3 and GitHub Desktop. The live draft updates about a minute after a push to `main`.

1. In GitHub Desktop, click **Fetch origin**, then **Pull origin** if it appears.
2. Change a file from the table below.
3. In the repo folder, run `python3 -X utf8 _build/build.py`
4. Preview: run `python3 -m http.server 8000` and open http://localhost:8000/ (or http://localhost:8000/rope-truck/).
5. Commit and push.

| To change | Edit |
| --- | --- |
| Words or sections on one page | `_build/pages/<page>.html` |
| A block shared by several pages (calculator, steps, equipment grid, services, training video) | `_build/partials/` |
| Menu, footer, bottom call to action, page titles, descriptions | `_build/build.py` |
| Colors, type, spacing | `css/site.css` |
| Behavior (menu, calculator, truck pointer) | `js/site.js` |
| Scroll animation | `js/motion.js` and `css/motion.css` |
| Photos and video | `assets/` |

## Good to know

- Do not edit the `.html` pages in the main folder or in `rope-truck/`. The build overwrites them. One build writes both versions.
- Use the local server to preview. Double-clicking `index.html` loads the page, but the truck will not follow the cursor.
- Every build changes the `?v=` number on every page, so all 16 pages show up as changed. Two people building at once will conflict. Tell each other before you start. If it happens, resolve the source files and run the build again.
- No em dashes in the copy. The build stops if it finds one.
- Keep `noindex` on every page until launch, and keep each page's file name.
- `rolloff-card.html` and `js/roll-off-truck.js` are generated. Their source is not in this repo. Ask Alise.
