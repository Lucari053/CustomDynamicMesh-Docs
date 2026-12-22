---
outline: [2, 3]
---

# Shared Types

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet Space {#emeshletspace}

Where a position or transform given to or returned by the component.

C++: `EMeshletSpace`

| Value | Description |
| --- | --- |
| **World** | The level's coordinates. |
| **Local** | The component's own coordinates. |

## Meshlet Select {#emeshletselect}

Boolean set operation mode applied during spatial triangle selection.

C++: `EMeshletSelect`

| Value | Description |
| --- | --- |
| **Replace** | Replaces the current selection with the newly found triangles. |
| **Add** | Adds the newly found triangles to the current selection (Union). |
| **Remove** | Removes the newly found triangles from the current selection (Difference). |
| **Intersect** | Retains only triangles that were already selected and also found (Intersection). |

## Meshlet Bone Weight {#fmeshletboneweight}

Represents a bone influence weight targeting a specific named skeletal bone.

C++: `FMeshletBoneWeight`

### Properties {#fmeshletboneweight-properties}

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Bone** | Name |  | Target bone name in the skeleton hierarchy. |
| **Weight** | Float | 1.0 | Influence weight value between 0.0 and 1.0. |

::: details C++
```cpp
#include "Core/MeshletTriangleArray.h"

FName Bone;
float Weight = 1.f;
```
:::

## Meshlet Nested Slot {#fmeshletnestedslot}

A material slot whose matter lies inside another's, its pieces stay with the matter around them.

C++: `FMeshletNestedSlot`

### Properties {#fmeshletnestedslot-properties}

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Inner** | Name |  | The slot inside, as named in the asset. |
| **Outer** | Name |  | The slot around it. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

FName Inner;
FName Outer;
```
:::
