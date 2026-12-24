# Collision

The collision of a meshlet component is a set of convex hulls. A cut carves them directly, without cooking, so physics keeps up with the mesh.

## Simulate

A meshlet component behaves like any other primitive component: set its collision profile, and turn on **Simulate Physics**. Separated pieces simulate on their own.

## Settings

| Setting | On | Effect |
| --- | --- | --- |
| **Collision Precision** | Component | The finest detail the collision keeps, in cm. Thin objects use a finer value on their own, so that a cut plank or log keeps its collision. |
| **Max Convexes Per Body** | Component | The most hulls a body may have. More follows holes better and costs more in contacts. |
| **Max Convexes**, **Max Convex Vertices** | Asset | The hulls before any cut. See [Preparing Assets](./assets#collision-settings). |

Small pieces use fewer and simpler hulls than large ones. This keeps a pile of debris cheap.

## When it is exact and when it is not

Convex hulls cannot hug a round hole. After many holes in the same place, the limit is reached and the collision becomes coarse there: something can rest on a hole you see through. Use [Meshlet Line Trace By Channel](./queries#which-trace) for what must follow the mesh exactly, such as bullets.

## See it

The collision views of the engine show the hulls of meshlet components, as edited: **Show > Collision**, and the **Player Collision** and **Visibility Collision** view modes.

## Skinned meshes

With **Bodies on Bones** on, the component makes one body per body of the physics asset, and moves it with its bone. **Skin Physics Asset** replaces the physics asset of the source mesh.
