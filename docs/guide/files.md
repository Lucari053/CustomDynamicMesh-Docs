# Import and Export

The plugin reads and writes OBJ and FBX files on its own, in the editor and in a packaged game. Players can export what they cut, or bring their own meshes.

## Export

```bp
UMeshletFileLibrary.ExportFBX
```

::: details C++
```cpp
const FString Path = FPaths::ProjectSavedDir() / TEXT("Export/Statue.fbx");
UMeshletFileLibrary::ExportFBX(Mesh, Path);
```
:::

The file holds the mesh as it is drawn, with its cuts. An FBX of a skinned mesh keeps its skeleton and weights. An OBJ comes with an MTL file that names the materials.

## Import

**Import Mesh File Async** reads a file without blocking the game. Give its result to a component with **Set Meshlet Asset**.

```bp
read = UMeshletImportAsync.ImportMeshFileAsync
give = UMeshletFileLibrary.SetMeshletAsset
read.On Imported > give
read.Asset > give.Asset
```

::: details C++
```cpp
UMeshletImportAsync::ImportAsync(Path, Materials, EMeshletFileAxes::YUp, 1.f, nullptr, [Mesh](UMeshletDataAsset* Asset)
{
    if (Asset) UMeshletFileLibrary::SetMeshletAsset(Mesh, Asset);
});
```

In your own code, make sure the component still exists when the import ends.
:::

**Materials** gives a material for each material name of the file. A name that is not in the list uses the default material.

Objects whose name starts with `UCX_` become the collision, as in the engine's importer. Without them, the plugin makes the collision from the mesh.

## Axes

| Axes | For files from |
| --- | --- |
| **Y Up** | Blender, Maya, 3ds Max |
| **Z Up** | Tools that write Z up, such as Unreal |

This only concerns OBJ files. An FBX says which axes it uses.

## Limits

- Textures and animations are not read or written.
- FBX files must be binary. Text FBX files are refused.
- An imported asset is not saved with the project. Import it again on the next launch.
- An imported mesh is not repaired. If it has holes, it is cut as a surface. See [Make Cut Ready](./assets#make-cut-ready).
