# Editing Geometry

You edit a mesh through a **Meshlet Triangle Array**: a selection of triangles of one component. Select the part to change, then act on the selection.

```bp
event = event Edit @1,1 -> Center:vector, Offset:vector
mesh = get @1,2 -> Meshlet:object
sphere = UMeshletComponent.OverlapSphere @2,1 Radius=20.0
move = UMeshletTriangleArray.TranslateVertices @3,1
mesh.Meshlet > sphere.Target
event > sphere > move
event.Center > sphere.Center
event.Offset > move.Offset
sphere.Return Value > move.Target
```

::: details C++
```cpp
UMeshletTriangleArray* Selection = Mesh->OverlapSphere(Center, 20.f);
Selection->TranslateVertices(Offset);
```
:::

## Why not keep triangle IDs

Every triangle has an ID, but **an ID is not permanent**. When a triangle is destroyed, its ID is free again, and a new triangle can take it. A cut or a boolean also replaces the triangles around it.

If you keep an ID and the mesh is edited, that ID can then mean another triangle, somewhere else on the mesh. Your next edit would change the wrong place, with no error.

A triangle array does not have this problem. The component tells it about each triangle that disappears, and the array drops it at once. What is left in the array is always what you selected.

::: warning
Only use an ID right away, in the same graph run that gave it to you. To keep a triangle for later, put it in a triangle array.
:::

## Select

A component gives you a new array:

| Node | Selects |
| --- | --- |
| **Overlap Sphere**, **Overlap Box**, **Overlap Cylinder** | The triangles that touch the shape |
| **Create Triangle Array** | Nothing yet |

An array can then change its own selection:

| Node | Effect |
| --- | --- |
| **Select Sphere**, **Select Box**, **Select Cylinder** | Selects by shape again. **Op** replaces, adds, removes or intersects. |
| **Select Connected** | Extends to every triangle joined to the selection |
| **Combine** | Mixes in another array |
| **Add Triangle** | Adds one triangle, such as the one a trace hit |

For example, a ring is a cylinder with a smaller one taken out:

```bp
mesh = get @1,1 -> Meshlet:object
big = UMeshletComponent.OverlapCylinder @2,1 Radius=30.0; Half Height=10.0
small = UMeshletTriangleArray.SelectCylinder @3,1 Radius=20.0; Half Height=10.0; Op=Remove
big > small
mesh.Meshlet > big.Target
big.Return Value > small.Target
```

## Act

| Node | Effect |
| --- | --- |
| **Translate Vertices** | Moves the selection |
| **Remove from Mesh** | Deletes the triangles |
| **Set Weights**, **Set Bone Weight**, **Add Bone Weight**, **Remove Bone** | Changes the [bone weights](./bones) |
| **Get Center**, **Get Bounds**, **Get Area**, **Get Average Normal** | Measures the selection |
| **Draw Debug** | Shows the selection |

## Keep a selection

Store the array in a variable. Without a variable, Unreal deletes it after a while.

Triangles made by a later edit do not enter the array. Select again if you need them. To know when the array loses triangles, bind **On Triangles Lost**:

```bp
bind = UMeshletTriangleArray.OnTrianglesLost @2,1
lost = event On Triangles Lost @3,1 -> Array:object, Lost:integer[]
sel = get @1,1 -> Selection:object
sel.Selection > bind.Target
```

Link the **Event** pin to the red event.

## Several edits at once

Each edit of an array shows at once, because **Commit** is on. When you make several edits in a row, turn **Commit** off, and call **Commit Geometry** once at the end.

```bp
sel = get @1,1 -> Selection:object
a = UMeshletTriangleArray.TranslateVertices @2,1 Commit=false
b = UMeshletTriangleArray.SetBoneWeight @3,1 Commit=false
c = UMeshletComponent.CommitGeometry @4,1
mesh = get @3,2 -> Meshlet:object
a > b > c
sel.Selection > a.Target
sel.Selection > b.Target
mesh.Meshlet > c.Target
```

::: tip
While a shape changes every frame, commit with **Collision** off. Turn it on for the last call.
:::

## Add geometry

**Add Vertex** and **Add Triangle** build new triangles on the component. They show after **Commit Geometry**.

```bp
a = UMeshletComponent.AddVertex @2,1
b = UMeshletComponent.AddVertex @3,1
c = UMeshletComponent.AddVertex @4,1
t = UMeshletComponent.AddTriangle @5,1
e = UMeshletComponent.CommitGeometry @6,1
mesh = get @1,1 -> Meshlet:object
a > b > c > t > e
mesh.Meshlet > a.Target
mesh.Meshlet > b.Target
mesh.Meshlet > c.Target
mesh.Meshlet > t.Target
mesh.Meshlet > e.Target
a.Return Value > t.Vertex A
b.Return Value > t.Vertex B
c.Return Value > t.Vertex C
```

If the new triangle cannot be seen, swap two of its vertices: it faces the other way. To add a whole volume, use a [boolean](./booleans) union instead.

::: details C++
```cpp
const int32 A = Mesh->AddVertex(P0, Normal, FVector2D(0, 0));
const int32 B = Mesh->AddVertex(P1, Normal, FVector2D(1, 0));
const int32 C = Mesh->AddVertex(P2, Normal, FVector2D(0, 1));
int32 Triangle;
Mesh->AddTriangle(A, B, C, Triangle);
Mesh->CommitGeometry();
```
:::

## Single vertices

**Set Vertex Position** moves one vertex. Vertex IDs follow the same rule as triangle IDs: use them right away. **Get Vertices** gives the ones of an array.

On a skinned mesh, a vertex has two positions:

| Node | Position |
| --- | --- |
| **Get Vertex Position** | As drawn, with the animation |
| **Rest Position** | Before the animation |

**Set Vertex Position** and **Add Vertex** work at rest. To move a vertex a little, read **Rest Position**, not **Get Vertex Position**. **Translate Vertices** does this for you.

## Undo everything

**Reset Geometry** drops all the edits of a component. A separated piece goes back to the shape it was born with.
