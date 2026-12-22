---
outline: [2, 3]
---

# Data Asset and Conversion

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet Data Asset {#umeshletdataasset}

The baked mesh a meshlet component draws: its meshlets, LOD levels, materials, collision hulls and, for a skinned mesh, its bones. Components share it, and their edits never change it.

C++: `UMeshletDataAsset`

## Properties {#umeshletdataasset-properties}

#### Skin

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Bones** | Array of Meshlet Bones |  | The bones of a skinned mesh. Details panel only, not in Blueprint graphs. |
| **Skin Source** | Soft Object Ptr< USkeletal Mesh> |  | The skeletal mesh the asset was converted from. Details panel only, not in Blueprint graphs. |
| **Pose Mesh** | Skeletal Mesh |  | The light skeletal mesh that plays the animation and poses this one. It is stored inside the asset. Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

TArray<FMeshletBone> Bones;
TSoftObjectPtr<USkeletalMesh> SkinSource;
USkeletalMesh* PoseMesh;
```
:::

#### Sockets

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Sockets** | Array of Meshlet Sockets |  | The source mesh's sockets, copied again at each bake. Details panel only, not in Blueprint graphs. |
| **Static Source** | Soft Object Ptr< UStatic Mesh> |  | The static mesh it was converted from, where its sockets come from (a skeletal one is SkinSource). Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

TArray<FMeshletSocket> Sockets;
TSoftObjectPtr<UStaticMesh> StaticSource;
```
:::

#### Materials

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Materials** | Array of Material Interfaces |  | The material of each slot. A component can override them. Details panel only, not in Blueprint graphs. |
| **Material Slots** | Array of Names |  | The name of each slot, in the order of Materials. Details panel only, not in Blueprint graphs. |
| **Interior Materials** | Array of Material Interfaces |  | Per slot (same order as Materials), the material of the faces a cut makes in its matter. Empty or null: the slot's own material. A component's "Interior &lt;slot&gt;" override wins over it. Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

TArray<UMaterialInterface*> Materials;
TArray<FName> MaterialSlots;
TArray<UMaterialInterface*> InteriorMaterials;
```
:::

#### Preview

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Preview Animation** | Soft Object Ptr< UAnimation Asset> |  | Animation asset played in the asset viewer for previewing skinned assets. Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

TSoftObjectPtr<UAnimationAsset> PreviewAnimation;
```
:::

#### Bounds

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Base Bounds** | Box 3f | ForceInit | Bounding box of the mesh at rest. Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

FBox3f BaseBounds = FBox3f(ForceInit);
```
:::

#### Cut

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Cut Ready** | Boolean | false | Whether the cut can take the asset as it is (closed, manifold, no part crossing another), measured by BakeAll. Details panel only, not in Blueprint graphs. |
| **Cut Issues** | String |  | What keeps the asset from the cut, empty when it is ready. Details panel only, not in Blueprint graphs. |
| **Cut Repair** | [Meshlet Repair Settings](./data-asset#fmeshletrepairsettings) |  | How Make Cut Ready treats an asset made of several shells. Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

bool bCutReady = false;
FString CutIssues;
FMeshletRepairSettings CutRepair;
```
:::

#### Nested Matter

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Nested Slots** | [Array of Meshlet Nested Slots](./types#fmeshletnestedslot) |  | Which slot lies inside which. Make Cavities hollows the matter around them. A component with no list of its own keeps them with the matter around them. Read only. |
| **Cavity Gap Mm** | Float | 0.3 | Room Make Cavities leaves around each nested shell, in millimetres. A cut then shows the matter around the shell, and the shell inside. At least 0.01. Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

TArray<FMeshletNestedSlot> NestedSlots;
float CavityGapMm = 0.3f;
```
:::

#### Collision

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Max Convexes** | Integer | 10 | Maximum number of convex hulls of the collision bake, fewer when the parts are convex enough. From 1 to 64. Details panel only, not in Blueprint graphs. |
| **Max Convex Vertices** | Integer | 32 | Maximum vertex count per convex hull element. From 6 to 255. Details panel only, not in Blueprint graphs. |
| **Convex Precision** | Integer | 40000 | Cells of the voxel grid the convex decomposition reads the mesh with, higher = slower. From 10000 to 1000000. Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

int32 MaxConvexes = 10;
int32 MaxConvexVertices = 32;
int32 ConvexPrecision = 40000;
```
:::

## Converter Utility {#uconverterutility}

Blueprint function library providing asset baking utilities. Converts standard Unreal Engine Static Meshes and Skeletal Meshes into optimized UMeshletDataAsset assets.

C++: `UConverterUtility`

### Bake Meshlets {#bakemeshlets}

Partitions a Static Mesh into optimized GPU meshlets, computes LOD cluster hierarchies and collision hulls, and saves the result as a new UMeshletDataAsset in the Content Browser.

```bp
UConverterUtility.BakeMeshlets
```

| Input | Type | Description |
| --- | --- | --- |
| **Source Mesh** | Static Mesh | Source static mesh to convert. |
| **Output Dir** | String | Folder in the Content Browser, ending with a slash ("/Game/Meshlets/"). |

::: details C++
```cpp
#include "Asset/ConverterUtility.h"

static void BakeMeshlets(UStaticMesh* SourceMesh, FString OutputDir);
```
:::

### Bake Skeletal Meshlets {#bakeskeletalmeshlets}

Converts a Skeletal Mesh into an optimized skinned meshlet asset, baking bone palettes, 4-bone vertex skin influences, and associated physics asset bodies.

```bp
UConverterUtility.BakeSkeletalMeshlets
```

| Input | Type | Description |
| --- | --- | --- |
| **Source Mesh** | Skeletal Mesh | Source skeletal mesh to convert. |
| **Output Dir** | String | Folder in the Content Browser, ending with a slash ("/Game/Meshlets/"). |

::: details C++
```cpp
#include "Asset/ConverterUtility.h"

static void BakeSkeletalMeshlets(USkeletalMesh* SourceMesh, FString OutputDir);
```
:::

## Meshlet Repair Settings {#fmeshletrepairsettings}

Settings of a Make Cut Ready, kept on the asset so a new conversion is repaired the same way. The defaults keep every shell.

C++: `FMeshletRepairSettings`

### Properties {#fmeshletrepairsettings-properties}

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Merge Crossing** | [Meshlet Repair Merge](./data-asset#emeshletrepairmerge) | Same Material Slot | Shells crossing each other merged into one. Shells left crossing stay as they are. Details panel only, not in Blueprint graphs. |
| **Remove Inner Shells** | Boolean | false | Drops every shell lying inside another one. The whole asset is taken as one solid and every crossing is merged. Details panel only, not in Blueprint graphs. |
| **Fill Holes** | Boolean | true | Closes the seams the repair leaves open. Details panel only, not in Blueprint graphs. |
| **Drop Broken Shells** | Boolean | false | A shell that cannot be closed is dropped and reported, instead of failing the whole repair. Details panel only, not in Blueprint graphs. |

::: details C++
```cpp
#include "Asset/MeshletDataAsset.h"

EMeshletRepairMerge MergeCrossing = EMeshletRepairMerge::SameSlot;
bool bRemoveInnerShells = false;
bool bFillHoles = true;
bool bDropBrokenShells = false;
```
:::

## Meshlet Repair Merge {#emeshletrepairmerge}

Which separate shells crossing each other Make Cut Ready merges into one.

C++: `EMeshletRepairMerge`

| Value | Description |
| --- | --- |
| **Same Material Slot** | Merges crossing shells that share a material slot. |
| **All Shells** | Merges every crossing shell, whatever its slot. |
| **None** | Merges nothing. Crossing shells stay as they are. |
