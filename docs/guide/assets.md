# Preparing Assets

## Convert

Right-click a static or skeletal mesh, then **Scripted Asset Actions > Convert to Dynamic Mesh**. The new asset is created next to the source mesh. The converter reads LOD 0 of the source mesh, its material slots and its sockets.

You can also convert from an editor Blueprint or C++ with [Bake Meshlets](../reference/data-asset#bakemeshlets) and [Bake Skeletal Meshlets](../reference/data-asset#bakeskeletalmeshlets). Both only work in the editor. To build an asset in a packaged game, see [Import and Export](./files).

When the source mesh changes, open the converted asset and click **Reimport From Source**. Your settings stay on the asset, but Make Cut Ready and Make Cavities have to be done again.

## The asset editor

Double-click a meshlet asset to open it. The toolbar shows:

| Button | Shows |
| --- | --- |
| **Rebuild** | Bakes the collision, bounds and levels of detail again. Use it after changing the collision settings. |
| **Collision** | The baked convex hulls. |
| **Bounds** | The bounds of the component. |
| **Bones**, **Sockets** | The skeleton and the sockets. |
| **Stats** | Triangle counts and memory. |
| **Cut Check** | What keeps the mesh from being cut: holes and bad edges in red, crossing parts in pink. |

<Shot src="/assets-editor.png" alt="The asset editor on a character that is not ready to be cut">Cut Check on a mesh that is not ready. Red marks holes and bad edges, pink marks parts that cross. The details on the right give the reason and the Make Cut Ready button.</Shot>

## Make Cut Ready

A cut has to know what is inside the mesh and what is outside. This needs closed shells: no hole, no edge shared by more than two triangles, no part crossing another.

When an asset is not ready, its details show the reason and a **Make Cut Ready** button. The button repairs the asset, not the source mesh. It has no undo, so convert again to go back.

The **Cut Repair** settings change how it works:

| Setting | Effect |
| --- | --- |
| **Merge Crossing** | Which crossing shells become one: those of the same material slot, all of them, or none. |
| **Remove Inner Shells** | Drops every shell that lies inside another. The mesh becomes one solid. Leave it off for a body with bones and organs. |
| **Fill Holes** | Closes the seams left open. |
| **Drop Broken Shells** | Drops a shell that cannot be closed, instead of stopping. |

::: warning Meshes with holes
An open mesh can still be cut, but it is treated as a surface. The cut makes no inner face, and you see through it.
:::

## Collision settings

The converter splits the mesh into convex hulls. Change these on the asset, then click **Rebuild**:

| Setting | Effect |
| --- | --- |
| **Max Convexes** | The most hulls to use. Simple shapes use fewer. |
| **Max Convex Vertices** | The detail of each hull. Raise it first when round shapes look too coarse. |
| **Convex Precision** | How finely the mesh is read. Higher takes longer to bake. |
