# Booleans

A boolean takes a shape out of a mesh, adds it, or keeps only what is inside it.

| Operation | Result |
| --- | --- |
| **Difference** | A hole in the shape of the tool |
| **Union** | The shape added to the mesh |
| **Intersection** | Only the part inside the shape |

## Shapes

**Boolean Box**, **Boolean Cylinder** and **Boolean Sphere** take a position, a rotation and a size.

```bp
hit = pure Break Hit Result @1,2 (Hit:struct) -> Impact Point:vector, Hit Component:object
cast = call Cast To MeshletComponent @2,1 (Object:object) -> :exec, Cast Failed:exec, As Meshlet Dynamic Mesh Component:object
hole = UMeshletBooleanLibrary.BooleanSphere @3,1 Radius=10.0
cast > hole
hit.Hit Component > cast.Object
cast.As Meshlet Dynamic Mesh Component > hole.Target
hit.Impact Point > hole.Center
```

**Boolean Component** uses the simple collision of another component, made of boxes and convexes.

```bp
UMeshletBooleanLibrary.BooleanComponent Operation=Union
```

::: details C++
```cpp
UMeshletBooleanLibrary::BooleanSphere(Mesh, EMeshletBoolOp::Difference, Hit.ImpactPoint, 10.f);
UMeshletBooleanLibrary::BooleanComponent(Mesh, EMeshletBoolOp::Union, ToolComponent);
```
:::

## Tolerance

Cylinders and spheres are made of flat faces. **Tolerance** is how far a face may stand from the true curve, in centimeters. A smaller value is rounder, and costs more.

## Repeated holes

Every hole adds convex hulls to the collision. When many holes are made in the same place, the collision becomes simpler to stay within **Max Convexes Per Body**. See [Collision](./collision).

## On an animated mesh

The shape is applied to the pose on screen, and the result follows the animation.

An operation can be refused where the animated mesh crosses itself in that pose. The mesh is then left intact. Try again in another pose.

## Limits

- An intersection with **Boolean Component** needs a tool made of a single convex.
- A boolean does not separate. Call [Separate Pieces](./separation) if the hole may cut the mesh in two.
