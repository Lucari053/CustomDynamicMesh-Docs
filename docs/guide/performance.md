# Performance

## Draw

- Intact instances of the same asset share their draws. A cut instance gets its own. Many copies of a few assets draw faster than many different assets.
- **Lod Scale** on a component draws it with fewer triangles. `r.Meshlet.LodPixels` does it for all of them.
- **Base Mesh Pixels** draws the intact mesh in place of a cut one, once it is smaller than this on screen. Set it to 0 if a silhouette must stay right at any distance.

## Edit and cut

- The cost of an edit follows its size. Several small edits spread over frames are smoother than a large one.
- Commit several edits of a [triangle array](./editing#several-edits-at-once) at once.
- Leave **Async** on.
- Make spheres and cylinders only as round as they need to be, with **Tolerance**.
- Turn on **Read Targets at Begin Play** on a blade if its first cut is slow. It costs memory for targets that are never cut.

## Physics

Physics is often the first limit, before the cuts. Pieces that touch cost more than anything else.

- Destroy small pieces when they no longer matter.
- Lower **Max Convexes Per Body** on objects that are cut many times.
- Give debris a collision profile that ignores other debris, when it suits your game.

## Traces

- On characters, leave **Trace Complex** off when you do not need the triangle. See [Trace Complex](./queries#trace-complex).
- Prefer a single trace to a **Multi** one **For Objects**, which goes through everything on the line.

## Characters

Use the [crowd system](./crowd).

## See what happens

The **Meshlets** entry of the viewport's view mode menu colors the meshes:

| View | Shows |
| --- | --- |
| Meshlets, Triangles | How the mesh is split, and its level of detail |
| Edition | What is intact and what was edited |
| Draw Sharing | Which instances share their draws |

In a game, use the console variable [`meshlet.Visualize`](../reference/console).
