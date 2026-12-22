# Bones and Weights

## Weights

Each vertex follows up to four bones. Their weights add up to 1.

Change the weights of a whole selection with a [triangle array](./editing):

```bp
mesh = get @1,1 -> Meshlet:object
box = UMeshletComponent.OverlapBox @2,1
w = UMeshletTriangleArray.SetBoneWeight @3,1 Weight=1.0
mesh.Meshlet > box.Target
box > w
box.Return Value > w.Target
```

The component has the same nodes for a single vertex:

| Function | Effect |
| --- | --- |
| **Get Vertex Weights** | Reads them |
| **Set Vertex Weights** | Replaces them all |
| **Set Vertex Bone Weight** | Sets one bone and scales the others |
| **Add Vertex Bone Weight** | Raises or lowers one bone |
| **Remove Vertex Bone** | Removes one bone |

Call **Commit Geometry** when you are done with single vertices. A triangle array commits by itself.

New vertices made by a cut take their weights from the surface around them. You have nothing to do.

## Bones made in game

**Add Bone** gives a component a new bone, under an existing one. It works on a static mesh too, which then becomes skinned.

```bp
add = UMeshletComponent.AddBone @2,1 Bone=Lid
box = UMeshletComponent.OverlapBox @3,1
w = UMeshletTriangleArray.SetBoneWeight @4,1 Bone=Lid; Weight=1.0
turn = UMeshletComponent.SetBoneLocalTransform @5,1 Bone=Lid
mesh = get @1,1 -> Meshlet:object
add > box > w > turn
mesh.Meshlet > add.Target
mesh.Meshlet > box.Target
mesh.Meshlet > turn.Target
box.Return Value > w.Target
```

::: details C++
```cpp
Mesh->AddBone(TEXT("Lid"), NAME_None, FTransform(HingePosition));
Mesh->OverlapBox(LidCenter, LidHalfSize, FRotator::ZeroRotator)->SetBoneWeight(TEXT("Lid"), 1.f);
Mesh->AddBoneCollision(TEXT("Lid"));
Mesh->SetBoneLocalTransform(TEXT("Lid"), Opened);
```
:::

- **Add Bone Collision** gives the bone a body of its own, made from the vertices it moves.
- **Remove Bone** gives its vertices back to its parent. **Restore Bone** undoes it.
- **Set Bone Editable** takes a bone of the asset away from the animation, so that you move it yourself. The bones under it follow and keep their own animation.

::: warning
A static mesh needs materials with **Used with Skeletal Mesh** before you add bones to it.
:::
