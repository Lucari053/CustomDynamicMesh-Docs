# Traces and Overlaps

A meshlet component has two surfaces: its **collision**, made of simple hulls, and its **triangles**, the ones you see. The traces of the engine meet the first. The plugin adds a line trace that can meet the second.

## Which trace to use {#which-trace}

| | Engine's **Line Trace** | **Meshlet Line Trace** |
| --- | --- | --- |
| Static meshlet component | Its collision hulls | Its triangles |
| Skinned meshlet component | The bodies of its physics asset | The bodies of its physics asset, or its triangles with **Trace Complex** on |
| Everything else in the level | Its collision | Its collision, the same way |
| Gives the triangle that was hit | No | Yes, when it meets triangles |
| Sphere, box and capsule versions | Yes | No |

- **Use the engine's traces** for what only needs to know that something is there: line of sight, ground checks, melee range, wide projectiles. **Sphere**, **Box** and **Capsule Trace By Channel** need no setup, and find meshlet components like any other.
- **Use Meshlet Line Trace** for what must land on the surface as it is drawn: bullets that go through a hole, impact effects, or finding the triangles to edit.

::: tip
The collision follows the edits too, but it is simpler than the mesh. A normal trace can miss a small hole, or stop slightly beside the surface. See [Collision](./collision#when-it-is-exact-and-when-it-is-not).
:::

## Line trace

**Meshlet Line Trace By Channel** has the pins of the engine's **Line Trace By Channel**, and one more output: **Out Meshlet Hit**, with the triangle.

```bp
trace = UMeshletTraceLibrary.MeshletLineTraceByChannel
hit = pure Break Hit Result @2,1 (Hit:struct) -> Impact Point:vector, Impact Normal:vector, Hit Component:object
trace.Out Hit > hit.Hit
```

The component must have query collision enabled and block the channel.

::: details C++
```cpp
FHitResult Hit;
if (UMeshletTraceLibrary::LineTrace(GetWorld(), Hit, Start, End, ECC_Visibility, FCollisionQueryParams()))
{
    UMeshletComponent* Mesh = Cast<UMeshletComponent>(Hit.GetComponent());
}
```
:::

### Trace Complex

On a **static** meshlet component, **Trace Complex** changes nothing: the trace always meets the triangles, at almost no cost.

On a **skinned** one, it chooses between speed and precision:

| Trace Complex | Meets | Out Hit | Out Meshlet Hit |
| --- | --- | --- | --- |
| Off | The bodies of the physics asset | The component and its **Bone Name** | Empty, its **Hit** is false |
| On | The triangles, in the pose on screen | The component | The triangle |

Leave it off unless you need the triangle. The triangles move with the animation, so they take longer to search. A skinned component without bodies is always met on its triangles.

For everything that is not a meshlet component, **Trace Complex** works as in the engine.

### All the versions

Each one is the counterpart of an engine node, and returns the same hits in the same order.

| Node | Returns |
| --- | --- |
| **Meshlet Line Trace By Channel**, **For Objects**, **By Profile** | The nearest hit |
| **Multi Meshlet Line Trace By Channel**, **By Profile** | What it overlaps on its way, then the first hit that blocks it |
| **Multi Meshlet Line Trace For Objects** | Everything on the line |

The multi versions give two arrays, **Out Hits** and **Out Meshlet Hits**, with the same indices. A meshlet component gives one hit on its triangles, the nearest. A skinned one with **Trace Complex** off can give several, one for each body on the line.

All the pins are in the [reference](../reference/trace).

## Overlaps

**Overlap Sphere**, **Overlap Box** and **Overlap Cylinder** give a [triangle array](./editing) with the triangles that touch the shape. This is the way to go from a place on the mesh to something you can edit.

```bp
UMeshletComponent.OverlapSphere Radius=10.0
```

They follow the pose on a skinned mesh, and all the edits made so far.

## Which bone was hit

**Get Triangle Bone** gives the bone that moves a triangle the most, at the point you hit. **Get Triangle Weights** gives them all. Both take the triangle ID of the trace, right after it, so the trace needs **Trace Complex** on.

```bp
trace = UMeshletTraceLibrary.MeshletLineTraceByChannel @1,1 Trace Complex=true
hit = pure Break Meshlet Hit Result @2,1 (Meshlet Hit Result:struct) -> Triangle Idx:integer, Position:vector
bone = UMeshletComponent.GetTriangleBone @3,1
trace.Out Meshlet Hit > hit.Meshlet Hit Result
mesh = get @2,2 -> Meshlet:object
mesh.Meshlet > bone.Target
hit.Triangle Idx > bone.Triangle ID
hit.Position > bone.Point
```

When you only need the bone of the body that was hit, leave **Trace Complex** off and read **Hit Bone Name** in **Out Hit**. The engine's traces fill it too.

::: details C++
```cpp
FCollisionQueryParams Params;
Params.bTraceComplex = true;
FMeshletHitResult MeshHit;
if (UMeshletTraceLibrary::LineTrace(GetWorld(), Hit, Start, End, ECC_Visibility, Params, &MeshHit) && MeshHit.bHit)
{
    const FName Bone = Mesh->GetTriangleBone(MeshHit.TriangleIdx, MeshHit.Position);
}
```
:::
