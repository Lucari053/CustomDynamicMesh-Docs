---
outline: [2, 3]
---

# Booleans, Slices and Separation

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet Boolean Library {#umeshletbooleanlibrary}

Takes a shape out of a mesh, adds it, or keeps only what lies inside it. Works on static and skinned meshes.

C++: `UMeshletBooleanLibrary`

### Boolean Box {#booleanbox}

Applies an oriented box boolean operation to Target.

```bp
UMeshletBooleanLibrary.BooleanBox
```

| Input | Type | Description |
| --- | --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |
| **Operation** | [Meshlet Bool Op](./boolean-slice#emeshletboolop) | Difference, Union or Intersection. |
| **Center** | Vector | Center of the shape, in world space. |
| **Rotation** | Rotator | Rotation of the shape, in world space. |
| **Half Extent** | Vector | Half size of the box on each axis, in centimeters. |
| **Async** | Boolean | True to work on background threads. The result then shows a few frames later. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if the operation was refused. With Async on, true means that it was accepted. |

::: details C++
```cpp
#include "CutPl/MeshletBoolean.h"

static bool BooleanBox(
    UMeshletComponent* Target,
    EMeshletBoolOp Operation,
    FVector Center,
    FRotator Rotation,
    FVector HalfExtent = FVector(10.0),
    bool bAsync = true);
```
:::

### Boolean Cylinder {#booleancylinder}

Applies an oriented cylinder boolean operation to Target, tessellated within the chordal Tolerance.

```bp
UMeshletBooleanLibrary.BooleanCylinder
```

| Input | Type | Description |
| --- | --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |
| **Operation** | [Meshlet Bool Op](./boolean-slice#emeshletboolop) | Difference, Union or Intersection. |
| **Center** | Vector | Center of the shape, in world space. |
| **Rotation** | Rotator | Rotation of the shape, in world space. |
| **Radius** | Float | Radius in centimeters. |
| **Half Height** | Float | Half the height of the cylinder, in centimeters. |
| **Tolerance** | Float | How far the flat faces may stand from the true curve, in centimeters. Smaller is rounder and slower. |
| **Async** | Boolean | True to work on background threads. The result then shows a few frames later. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if the operation was refused. With Async on, true means that it was accepted. |

::: details C++
```cpp
#include "CutPl/MeshletBoolean.h"

static bool BooleanCylinder(
    UMeshletComponent* Target,
    EMeshletBoolOp Operation,
    FVector Center,
    FRotator Rotation,
    float Radius = 10.f,
    float HalfHeight = 10.f,
    float Tolerance = 0.5f,
    bool bAsync = true);
```
:::

### Boolean Sphere {#booleansphere}

Applies a sphere boolean operation to Target, tessellated within the chordal Tolerance.

```bp
UMeshletBooleanLibrary.BooleanSphere
```

| Input | Type | Description |
| --- | --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |
| **Operation** | [Meshlet Bool Op](./boolean-slice#emeshletboolop) | Difference, Union or Intersection. |
| **Center** | Vector | Center of the shape, in world space. |
| **Radius** | Float | Radius in centimeters. |
| **Tolerance** | Float | How far the flat faces may stand from the true curve, in centimeters. Smaller is rounder and slower. |
| **Async** | Boolean | True to work on background threads. The result then shows a few frames later. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if the operation was refused. With Async on, true means that it was accepted. |

::: details C++
```cpp
#include "CutPl/MeshletBoolean.h"

static bool BooleanSphere(
    UMeshletComponent* Target,
    EMeshletBoolOp Operation,
    FVector Center,
    float Radius = 10.f,
    float Tolerance = 0.5f,
    bool bAsync = true);
```
:::

### Boolean Component {#booleancomponent}

Applies a boolean with the simple collision (boxes and convexes) of another component. An intersection needs a tool made of a single convex.

```bp
UMeshletBooleanLibrary.BooleanComponent
```

| Input | Type | Description |
| --- | --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |
| **Operation** | [Meshlet Bool Op](./boolean-slice#emeshletboolop) | Difference, Union or Intersection. |
| **Tool** | Primitive Component | The component whose simple collision is used as the shape. |
| **Async** | Boolean | True to work on background threads. The result then shows a few frames later. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if the operation was refused. With Async on, true means that it was accepted. |

::: details C++
```cpp
#include "CutPl/MeshletBoolean.h"

static bool BooleanComponent(
    UMeshletComponent* Target,
    EMeshletBoolOp Operation,
    UPrimitiveComponent* Tool,
    bool bAsync = true);
```
:::

## Meshlet Slice Library {#umeshletslicelibrary}

Instant cuts along a plane or a rectangle, which remove no matter. Work on static meshes and on skinned meshes as posed.

C++: `UMeshletSliceLibrary`

### Slice by Plane {#slicebyplane}

Cuts Target along an infinite world-space plane defined by Point and Normal, optionally separating detached islands.

```bp
UMeshletSliceLibrary.SliceByPlane
```

| Input | Type | Description |
| --- | --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |
| **Point** | Vector | A point of the plane, in world space. |
| **Normal** | Vector | Normal vector. |
| **Separate** | Boolean | True to turn the detached parts into their own components. |
| **Impulse** | Float | Upward speed given to the detached pieces, in cm/s. |
| **Async** | Boolean | True to work on background threads. The result then shows a few frames later. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if the slice could not be done. |

::: details C++
```cpp
#include "CutPl/MeshletSlice.h"

static bool SliceByPlane(
    UMeshletComponent* Target,
    FVector Point,
    FVector Normal,
    bool bSeparate = true,
    float Impulse = 0.f,
    bool bAsync = true);
```
:::

### Slice by Rectangle {#slicebyrectangle}

Cuts along a rectangle. Only the sections wholly inside it are cut.

```bp
UMeshletSliceLibrary.SliceByRectangle
```

| Input | Type | Description |
| --- | --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |
| **Center** | Vector | Center of the rectangle, in world space. |
| **Rotation** | Rotator | Rotation of the rectangle, in world space. |
| **Half Size** | Vector 2D | Half size of the rectangle, in centimeters. |
| **Separate** | Boolean | True to turn the detached parts into their own components. |
| **Impulse** | Float | Upward speed given to the detached pieces, in cm/s. |
| **Async** | Boolean | True to work on background threads. The result then shows a few frames later. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if the slice could not be done. |

::: details C++
```cpp
#include "CutPl/MeshletSlice.h"

static bool SliceByRectangle(
    UMeshletComponent* Target,
    FVector Center,
    FRotator Rotation,
    FVector2D HalfSize = FVector2D(50.0, 50.0),
    bool bSeparate = true,
    float Impulse = 0.f,
    bool bAsync = true);
```
:::

## Meshlet Separate Async {#umeshletseparateasync}

Blueprint node that turns the disconnected parts of a mesh into separate components, without blocking the game.

C++: `UMeshletSeparateAsync`

### Separate Pieces {#separatepiecesasync}

Finds the parts a cut disconnected and turns each one, except the largest, into its own meshlet component simulating physics.

```bp
UMeshletSeparateAsync.SeparatePiecesAsync
```

| Input | Type | Description |
| --- | --- | --- |
| **Component** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The target meshlet component to analyze and separate. |
| **In Impulse** | Float | Upward speed given to each new piece, in cm/s. |

| Output | Type | Description |
| --- | --- | --- |
| **Separated** | Exec | The separation is over. Pieces is empty when the mesh was still in one part. |
| **Failed** | Exec | The separation could not start: no component or asset, or another separation is already running on it. |

::: details C++
```cpp
#include "Components/MeshletSeparateAsync.h"

static UMeshletSeparateAsync* SeparatePiecesAsync(
    UMeshletComponent* Component,
    float InImpulse = 300.0f);
```
:::

## Meshlet Bool Op {#emeshletboolop}

What a boolean does with its shape.

C++: `EMeshletBoolOp`

| Value | Description |
| --- | --- |
| **Difference** | Removes the shape's volume from the target. |
| **Union** | Adds the shape's volume to the target. |
| **Intersection** | Keeps only what lies inside the shape. |
