# Separating Pieces

Separation looks for the parts of a mesh that no longer touch. The largest stays on the component. Each of the others becomes a new meshlet component on the same actor, simulating physics.

## Separate

```bp
split = UMeshletSeparateAsync.SeparatePiecesAsync In Impulse=200.0
each = call For Each Loop (Array:object[]) -> Loop Body:exec, Array Element:object, Array Index:integer, Completed:exec
split.Separated > each
split.Pieces > each.Array
```

| Output | Meaning |
| --- | --- |
| **Separated** | The work is done. **Pieces** holds the new components. It is empty when the mesh was still in one part. |
| **Failed** | It could not start: no asset, or another separation is already running on this component. |

**In Impulse** is the upward speed given to the pieces, in cm/s. The work runs on background threads. Pieces also keep the speed the mesh had.

::: details C++
```cpp
Mesh->OnPiecesSeparated.AddUniqueDynamic(this, &AMyActor::OnPieces);
Mesh->SeparatePieces(200.f);
```
:::

## What a piece keeps

- The materials, nested slots and locked slots of its parent.
- Its place in the pose, on a skinned mesh. With a physics asset, it also keeps its bones and falls as a ragdoll.

What a piece does **not** take:

- **Overlap events.** They are turned off to keep many falling pieces cheap. Call **Set Generate Overlap Events** on the pieces that need them.
- **The collision profile**, when the piece is a rigid object. Call **Set Collision Profile Name** on the pieces if the default does not suit your game.

## Attached components

Components attached to the mesh go with the piece they stood on. Turn off **Reattach Children to Pieces** to keep them all on the original.

## Find the cut face

**Get Cut Face** gives the center, the direction and the area of the largest cut face of a piece. Use it to place an effect on it.

```bp
UMeshletComponent.GetCutFace
```
