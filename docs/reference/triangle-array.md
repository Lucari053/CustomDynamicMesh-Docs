---
outline: [2, 3]
---

# Triangle Array

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

A selection of triangles of one meshlet component. It stays valid when the mesh changes: triangles that disappear leave it.

C++: `UMeshletTriangleArray`

## Properties {#umeshlettrianglearray-properties}

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Triangle IDs** | Set of Integers |  | Set of currently selected triangle IDs (read-only in Blueprints). Read only. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

TSet<int32> TriangleIDs;
```
:::

## Events {#umeshlettrianglearray-events}

### On Triangles Lost {#umeshlettrianglearray-ontriangleslost}

Delegate fired when triangles are removed or separated from the parent component.

```bp
UMeshletTriangleArray.OnTrianglesLost
```

| Output | Type |
| --- | --- |
| **Array** | [Meshlet Triangle Array](./triangle-array) |
| **Lost** | Array of Integers |

## Functions

### Add Triangle {#addtriangle}

Adds a single triangle to the selection.

```bp
UMeshletTriangleArray.AddTriangle
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | ID of the triangle. Valid until the next edit of the mesh. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void AddTriangle(int32 TriangleID);
```
:::

### Remove Triangle {#removetriangle}

Removes a single triangle from the selection.

```bp
UMeshletTriangleArray.RemoveTriangle
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | ID of the triangle. Valid until the next edit of the mesh. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void RemoveTriangle(int32 TriangleID);
```
:::

### Add Triangles {#addtriangles}

Adds an array of triangle IDs to the selection.

```bp
UMeshletTriangleArray.AddTriangles
```

| Input | Type | Description |
| --- | --- | --- |
| **IDs** | Array of Integers | IDs of the triangles. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void AddTriangles(const TArray<int32>& IDs);
```
:::

### Remove Triangles {#removetriangles}

Removes an array of triangle IDs from the selection.

```bp
UMeshletTriangleArray.RemoveTriangles
```

| Input | Type | Description |
| --- | --- | --- |
| **IDs** | Array of Integers | IDs of the triangles. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void RemoveTriangles(const TArray<int32>& IDs);
```
:::

### Clear {#clear}

Clears all triangles from the selection.

```bp
UMeshletTriangleArray.Clear
```

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void Clear();
```
:::

### Contains {#contains}

Checks whether a specific triangle is present in this selection.

```bp
UMeshletTriangleArray.Contains
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | ID of the triangle. Valid until the next edit of the mesh. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the triangle is selected. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

bool Contains(int32 TriangleID);
```
:::

### Num {#num}

Returns the number of triangles in the selection.

```bp
UMeshletTriangleArray.Num
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The number of triangles. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

int32 Num();
```
:::

### Is Empty {#isempty}

Returns true if the selection contains no triangles.

```bp
UMeshletTriangleArray.IsEmpty
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if nothing is selected. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

bool IsEmpty();
```
:::

### To Array {#toarray}

Converts the triangle ID set into a TArray.

```bp
UMeshletTriangleArray.ToArray
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Array of Integers | The IDs of the triangles. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

TArray<int32> ToArray();
```
:::

### Get Component {#getcomponent}

Returns the parent MeshletComponent that owns this triangle array.

```bp
UMeshletTriangleArray.GetComponent
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component the triangles belong to. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

UMeshletComponent* GetComponent();
```
:::

### Select Sphere {#selectsphere}

Selects triangles overlapping a spherical volume in world space.

```bp
UMeshletTriangleArray.SelectSphere
```

| Input | Type | Description |
| --- | --- | --- |
| **Center** | Vector | Center of the sphere in world coordinates. |
| **Radius** | Float | Sphere radius in centimeters. |
| **Op** | [Meshlet Select](./types#emeshletselect) | Set operation (Replace, Add, Remove, Intersect). |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void SelectSphere(FVector Center, float Radius, EMeshletSelect Op = EMeshletSelect::Replace);
```
:::

### Select Box {#selectbox}

Selects triangles overlapping an oriented bounding box in world space.

```bp
UMeshletTriangleArray.SelectBox
```

| Input | Type | Description |
| --- | --- | --- |
| **Center** | Vector | Center of the box in world coordinates. |
| **Half Extent** | Vector | Half-extents along the local axes (X, Y, Z). |
| **Rotation** | Rotator | World orientation of the bounding box. |
| **Op** | [Meshlet Select](./types#emeshletselect) | Set operation (Replace, Add, Remove, Intersect). |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void SelectBox(
    FVector Center,
    FVector HalfExtent,
    FRotator Rotation,
    EMeshletSelect Op = EMeshletSelect::Replace);
```
:::

### Select Cylinder {#selectcylinder}

Selects triangles overlapping an oriented cylinder in world space.

```bp
UMeshletTriangleArray.SelectCylinder
```

| Input | Type | Description |
| --- | --- | --- |
| **Center** | Vector | Center of the cylinder in world coordinates. |
| **Radius** | Float | Cylinder radius in centimeters. |
| **Half Height** | Float | Cylinder half-height along its central axis. |
| **Rotation** | Rotator | World orientation of the cylinder. |
| **Op** | [Meshlet Select](./types#emeshletselect) | Set operation (Replace, Add, Remove, Intersect). |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void SelectCylinder(
    FVector Center,
    float Radius,
    float HalfHeight,
    FRotator Rotation,
    EMeshletSelect Op = EMeshletSelect::Replace);
```
:::

### Select Connected {#selectconnected}

Expands the current selection to include all triangles belonging to any connected topological island touched by the selection.

```bp
UMeshletTriangleArray.SelectConnected
```

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void SelectConnected();
```
:::

### Combine {#combine}

Combines this triangle selection with another triangle array using a set operation.

```bp
UMeshletTriangleArray.Combine
```

| Input | Type | Description |
| --- | --- | --- |
| **Other** | [Meshlet Triangle Array](./triangle-array) | The other array, of the same component. |
| **Op** | [Meshlet Select](./types#emeshletselect) | How the two selections combine. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void Combine(const UMeshletTriangleArray* Other, EMeshletSelect Op);
```
:::

### Copy {#copy}

Creates an independent clone of this triangle array.

```bp
UMeshletTriangleArray.Copy
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Triangle Array](./triangle-array) | A new array with the same triangles. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

UMeshletTriangleArray* Copy();
```
:::

### Get Vertices {#getvertices}

Collects all unique vertex IDs referenced by the selected triangles.

```bp
UMeshletTriangleArray.GetVertices
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Array of Integers | The IDs of the vertices, each one once. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

TArray<int32> GetVertices();
```
:::

### Get Bounds {#getbounds}

Computes the axis-aligned bounding box (AABB) encapsulating all selected triangles in world space.

```bp
UMeshletTriangleArray.GetBounds
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Box | The box around the triangles, in world space. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

FBox GetBounds();
```
:::

### Get Area {#getarea}

Computes the total surface area of all selected triangles in square centimeters.

```bp
UMeshletTriangleArray.GetArea
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Float | The area, in square centimeters. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

float GetArea();
```
:::

### Get Center {#getcenter}

Computes the geometric center (centroid) of all selected triangles in world space.

```bp
UMeshletTriangleArray.GetCenter
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Vector | The center, in world space. Larger triangles count more. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

FVector GetCenter();
```
:::

### Get Average Normal {#getaveragenormal}

Computes the unweighted average surface normal of all selected triangles.

```bp
UMeshletTriangleArray.GetAverageNormal
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Vector | The average direction, in world space. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

FVector GetAverageNormal();
```
:::

### Remove from Mesh {#removefrommesh}

Deletes all selected triangles from the parent mesh component and clears this array.

```bp
UMeshletTriangleArray.RemoveFromMesh
```

| Input | Type | Description |
| --- | --- | --- |
| **Commit** | Boolean | If true, immediately commits the modification to the GPU. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | Total number of triangles deleted. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

int32 RemoveFromMesh(bool bCommit = true);
```
:::

### Translate Vertices {#translatevertices}

Translates all vertices referenced by the selected triangles by a world-space offset vector.

```bp
UMeshletTriangleArray.TranslateVertices
```

| Input | Type | Description |
| --- | --- | --- |
| **Offset** | Vector | World-space translation vector in centimeters. |
| **Commit** | Boolean | If true, immediately flushes changes to the GPU. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void TranslateVertices(FVector Offset, bool bCommit = true);
```
:::

### Set Weights {#setweights}

Assigns bone weights across all vertices referenced by the selected triangles. Up to 4 weights are preserved and normalized to sum to 1.0.

```bp
UMeshletTriangleArray.SetWeights
```

| Input | Type | Description |
| --- | --- | --- |
| **Weights** | [Array of Meshlet Bone Weights](./types#fmeshletboneweight) | Bone influences to apply. |
| **Commit** | Boolean | If true, immediately flushes changes to the GPU. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | Total number of vertices modified. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

int32 SetWeights(const TArray<FMeshletBoneWeight>& Weights, bool bCommit = true);
```
:::

### Set Bone Weight {#setboneweight}

Sets the weight share of a specific bone across all selected vertices.

```bp
UMeshletTriangleArray.SetBoneWeight
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone. |
| **Weight** | Float | The share of the bone, from 0 to 1. The other bones are scaled to fit. |
| **Commit** | Boolean | Shows the change right away. Turn it off to make several edits, then call Commit Geometry once. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The number of vertices changed. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

int32 SetBoneWeight(FName Bone, float Weight, bool bCommit = true);
```
:::

### Add Bone Weight {#addboneweight}

Adds a delta weight offset to a specific bone across all selected vertices.

```bp
UMeshletTriangleArray.AddBoneWeight
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone. |
| **Delta** | Float | What to add to the share of the bone. Negative lowers it. |
| **Commit** | Boolean | Shows the change right away. Turn it off to make several edits, then call Commit Geometry once. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The number of vertices changed. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

int32 AddBoneWeight(FName Bone, float Delta, bool bCommit = true);
```
:::

### Remove Bone {#removebone}

Removes a bone influence from all selected vertices, distributing its share among remaining bones.

```bp
UMeshletTriangleArray.RemoveBone
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone. |
| **Commit** | Boolean | Shows the change right away. Turn it off to make several edits, then call Commit Geometry once. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The number of vertices changed. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

int32 RemoveBone(FName Bone, bool bCommit = true);
```
:::

### Draw Debug {#drawdebug}

Renders debug wireframe overlays for all selected triangles in the viewport.

```bp
UMeshletTriangleArray.DrawDebug
```

| Input | Type | Description |
| --- | --- | --- |
| **Color** | Linear Color | Line color. |
| **Duration** | Float | Display duration in seconds (0 = single frame). |
| **Thickness** | Float | Line thickness in centimeters. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

void DrawDebug(
    FLinearColor Color = FLinearColor::Green,
    float Duration = 0.f,
    float Thickness = 0.f);
```
:::
