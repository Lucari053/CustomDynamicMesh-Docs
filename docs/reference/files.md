---
outline: [2, 3]
---

# Import and Export

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet File Library {#umeshletfilelibrary}

Meshes to files and back, at runtime and in the editor, with no engine importer: OBJ and FBX written and read by the plugin. A component is written as it is drawn (its cuts and booleans in), a file read becomes a transient meshlet asset.

C++: `UMeshletFileLibrary`

### Export OBJ {#exportobj}

Writes what a component draws as an OBJ, with a MTL naming its material slots beside it.

```bp
UMeshletFileLibrary.ExportOBJ
```

| Input | Type | Description |
| --- | --- | --- |
| **Component** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component, edited or not. |
| **File Path** | String | The .obj to write (the .mtl takes its name). |
| **Posed** | Boolean | A skinned component as posed now, else at rest. |
| **Axes** | [Meshlet File Axes](./files#emeshletfileaxes) | The file's axes. |
| **Scale** | Float | File units a centimeter (0.01 writes meters). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if written. |

::: details C++
```cpp
#include "Formats/MeshletFileLibrary.h"

static bool ExportOBJ(
    UMeshletComponent* Component,
    const FString& FilePath,
    bool bPosed = true,
    EMeshletFileAxes Axes = EMeshletFileAxes::YUp,
    float Scale = 1.f);
```
:::

### Import OBJ {#importobj}

Reads an OBJ into a new transient meshlet asset, ready for a component (SetMeshletAsset). Polygons are triangulated, missing normals and the tangents are computed, objects named UCX_ become its collision.

```bp
UMeshletFileLibrary.ImportOBJ
```

| Input | Type | Description |
| --- | --- | --- |
| **File Path** | String | The .obj to read. |
| **Materials** | Map of Names to Material Interfaces | Per material name of the file (usemtl), the material to draw it with (default material if none). |
| **Axes** | [Meshlet File Axes](./files#emeshletfileaxes) | The file's axes. |
| **Scale** | Float | File units a centimeter (0.01 reads meters). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Data Asset](./data-asset#umeshletdataasset) | The asset, null if the file cannot be read or holds no triangle. |

::: details C++
```cpp
#include "Formats/MeshletFileLibrary.h"

static UMeshletDataAsset* ImportOBJ(
    const FString& FilePath,
    const TMap<FName, UMaterialInterface*>& Materials,
    EMeshletFileAxes Axes = EMeshletFileAxes::YUp,
    float Scale = 1.f);
```
:::

### Export FBX {#exportfbx}

Writes what a component draws as a binary FBX (7.4), its material slots as materials. The scene carries its axes and unit, as Unreal's FBX export writes them (Z up, centimeters). A skinned component is written skinned: its mesh at the bind, its skeleton, weights and bind pose; bones added at runtime make it written as posed instead.

```bp
UMeshletFileLibrary.ExportFBX
```

| Input | Type | Description |
| --- | --- | --- |
| **Component** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component, edited or not. |
| **File Path** | String | The .fbx to write. |
| **Posed** | Boolean | The skeleton (or a mesh written unskinned) as posed now, else at rest. |
| **Scale** | Float | File units a centimeter (0.01 writes meters). |
| **Compress** | Boolean | Arrays zlib compressed: a file about 4 times smaller, written several times slower. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if written. |

::: details C++
```cpp
#include "Formats/MeshletFileLibrary.h"

static bool ExportFBX(
    UMeshletComponent* Component,
    const FString& FilePath,
    bool bPosed = true,
    float Scale = 1.f,
    bool bCompress = false);
```
:::

### Import FBX {#importfbx}

Reads a binary FBX into a new transient meshlet asset: every mesh of the scene where it stands, merged, in the scene's axes and unit. Models named UCX_ become its collision. A skinned mesh keeps its skeleton and weights.

```bp
UMeshletFileLibrary.ImportFBX
```

| Input | Type | Description |
| --- | --- | --- |
| **File Path** | String | The .fbx to read. |
| **Materials** | Map of Names to Material Interfaces | Per material name of the file, the material to draw it with (default material if none). |
| **Scale** | Float | Extra scale on the scene's own unit. |
| **Skeleton** | Skeletal Mesh | For a skinned file, the skeletal mesh whose animation poses it (same bone names). Null: drawn at its bind until a pose source is given (SetPoseSource). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Data Asset](./data-asset#umeshletdataasset) | The asset, null if the file cannot be read or holds no triangle. |

::: details C++
```cpp
#include "Formats/MeshletFileLibrary.h"

static UMeshletDataAsset* ImportFBX(
    const FString& FilePath,
    const TMap<FName, UMaterialInterface*>& Materials,
    float Scale = 1.f,
    USkeletalMesh* Skeleton = nullptr);
```
:::

### Set Meshlet Asset {#setmeshletasset}

Gives a component another meshlet asset, an imported one for instance. Its edits are dropped.

```bp
UMeshletFileLibrary.SetMeshletAsset
```

| Input | Type | Description |
| --- | --- | --- |
| **Component** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |
| **Asset** | [Meshlet Data Asset](./data-asset#umeshletdataasset) | The asset it will draw. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the component took it. |

::: details C++
```cpp
#include "Formats/MeshletFileLibrary.h"

static bool SetMeshletAsset(UMeshletComponent* Component, UMeshletDataAsset* Asset);
```
:::

## Meshlet Import Async {#umeshletimportasync}

An OBJ or FBX read and baked on the workers, the game never waiting on it: only the asset object is made on the game thread. The asset is told on the game thread once ready.

C++: `UMeshletImportAsync`

### Import Mesh File Async {#importmeshfileasync}

Reads an OBJ or an FBX (by its extension) into a new transient meshlet asset, on the workers.

```bp
UMeshletImportAsync.ImportMeshFileAsync
```

| Input | Type | Description |
| --- | --- | --- |
| **File Path** | String | The .obj or .fbx. |
| **Materials** | Map of Names to Material Interfaces | Per material name of the file, the material to draw it with (default material if none). |
| **Axes** | [Meshlet File Axes](./files#emeshletfileaxes) | An OBJ's axes (an FBX names its own). |
| **Scale** | Float | File units a centimeter for an OBJ, extra scale on the scene's unit for an FBX. |
| **Skeleton** | Skeletal Mesh | A skinned FBX's skeletal mesh, whose animation poses it (same bone names), else null. |

| Output | Type | Description |
| --- | --- | --- |
| **On Imported** | Exec | The asset is ready, give it to a component (SetMeshletAsset). |
| **On Failed** | Exec | The file could not be read or held no triangle. |

::: details C++
```cpp
#include "Formats/MeshletImportAsync.h"

static UMeshletImportAsync* ImportMeshFileAsync(
    const FString& FilePath,
    const TMap<FName, UMaterialInterface*>& Materials,
    EMeshletFileAxes Axes = EMeshletFileAxes::YUp,
    float Scale = 1.f,
    USkeletalMesh* Skeleton = nullptr);
```
:::

## Meshlet File Axes {#emeshletfileaxes}

How a file's axes stand against Unreal's (Z up, left handed, centimeters).

C++: `EMeshletFileAxes`

| Value | Description |
| --- | --- |
| **YUp** | Y up, right handed: what Blender, Maya and 3ds Max write and read. |
| **ZUp** | Z up, right handed: what Unreal's Interchange reads an OBJ as. |
