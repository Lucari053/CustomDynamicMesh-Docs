# Introduction

Custom Dynamic Mesh edits meshes while the game runs. You can move vertices, add and remove matter, and cut along the path of a blade, on static and animated meshes.

It is made for edits that happen often, such as every frame. A mesh is split into **meshlets**, small groups of at most 124 triangles. An edit only rebuilds the meshlets it touches, so its cost depends on the size of the edit, not on the size of the mesh.

## What it can do

- **Edit geometry:** select triangles by shape, then move, remove or reweight them.
- **Cut incrementally:** a blade cuts a little more on each frame, along the exact path it follows.
- **Add and remove volumes:** boxes, cylinders, spheres and other components.
- **Keep physics in step:** collision follows each edit, and detached parts become physics objects.
- **Work on skinned meshes:** the same tools work during an animation or a ragdoll.
- **Store the result:** save and restore edits, and read or write OBJ and FBX files in a packaged game.

## How it is organised

| Piece | Role |
| --- | --- |
| **Meshlet Data Asset** | The converted mesh, in the Content Browser. All the components that use it share it, and nothing changes it in game. |
| **Meshlet Dynamic Mesh Component** | Draws an asset in the world and holds the edits of its own instance. The guides call it a meshlet component. |
| **Meshlet Triangle Array** | A selection of triangles of a component. This is what you edit with. |
| **Meshlet Blade Component** | Cuts the meshlet components it is given, wherever it moves. |

Everything works from Blueprint. The guides show Blueprint graphs, with the C++ version folded below them.

## What it does not do

- **No replication.** The plugin sends nothing over the network. In multiplayer, replicate your own actions and apply them on each machine.
- **One UV channel**, and no vertex colors.
- **Four bone influences** per vertex.
- **No Nanite.** The plugin has its own continuous levels of detail.
