# Traces and Overlaps

The collision of a mesh is made of convex hulls, so a normal trace can miss a small hole or hit slightly beside the surface. The plugin also gives exact queries, on the triangles as they are drawn.

## Line trace

**Meshlet Line Trace By Channel** works like the engine's **Line Trace By Channel**. It hits meshlet components on their triangles, and everything else on its collision.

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

## Overlaps

**Overlap Sphere**, **Overlap Box** and **Overlap Cylinder** give a [triangle array](./editing) with the triangles that touch the shape. This is the way to go from a place on the mesh to something you can edit.

```bp
UMeshletComponent.OverlapSphere Radius=10.0
```

They follow the pose on a skinned mesh, and all the edits made so far.

## Which bone was hit

**Get Triangle Bone** gives the bone that moves a triangle the most, at the point you hit. **Get Triangle Weights** gives them all. Both take the triangle ID of the trace, right after it.

```bp
trace = UMeshletTraceLibrary.MeshletLineTraceByChannel @1,1
hit = pure Break Meshlet Hit Result @2,1 (Meshlet Hit Result:struct) -> Triangle Idx:integer, Position:vector
bone = UMeshletComponent.GetTriangleBone @3,1
trace.Out Meshlet Hit > hit.Meshlet Hit Result
mesh = get @2,2 -> Meshlet:object
mesh.Meshlet > bone.Target
hit.Triangle Idx > bone.Triangle ID
hit.Position > bone.Point
```

A normal engine trace against a skinned component also fills **Hit Bone Name**, when it uses bodies on bones.

::: details C++
```cpp
FMeshletHitResult MeshHit;
if (UMeshletTraceLibrary::LineTrace(GetWorld(), Hit, Start, End, ECC_Visibility, FCollisionQueryParams(), &MeshHit) && MeshHit.bHit)
{
    const FName Bone = Mesh->GetTriangleBone(MeshHit.TriangleIdx, MeshHit.Position);
}
```
:::
