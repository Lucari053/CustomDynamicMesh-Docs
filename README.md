# Custom Dynamic Mesh documentation

| Command | Effect |
| --- | --- |
| `npm install` | Once, after cloning |
| `npm run dev` | Shows the site while you write, at http://localhost:5173 |
| `npm run reference` | Writes `docs/reference` again from the plugin's headers |
| `npm run build` | Builds the site in `docs/.vitepress/dist` |
| `python tools/links.py` | Checks every link of the built site |

- The guides are in `docs/guide`, the menus in `docs/.vitepress/config.mts`.
- `docs/reference` is generated, except `console.md`. To change a text, change the comment in the header, or add it to `tools/overrides.json`.
- Blueprint graphs are ` ```bp ` blocks. Their syntax is at the top of `docs/.vitepress/bp.ts`, and the build stops on a node or pin that does not exist.
- `SCREENSHOTS.md` explains how to change or add a picture.

Pushing to `main` on GitHub publishes the site (Settings > Pages > Source: GitHub Actions).
