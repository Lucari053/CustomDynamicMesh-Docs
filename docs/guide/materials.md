# Materials

A component has the material slots of its asset, plus one interior slot for each.

## Cut faces

The faces made by a cut use the interior slot of the matter they cross. A slot named `Wood` has an interior slot named `Interior Wood`.

<Shot src="/cut-face-material.png" alt="A white block cut in two, with a red material on the cut face">A block cut in two. The outside keeps its material, and the cut face takes the interior one.</Shot>

The material is the first one set in this list:

1. The component's override on the interior slot.
2. The asset's **Interior Materials** entry for the slot.
3. The slot's own material.

To set it in game:

```bp
call Set Material by Name (Target:object=self, Material Slot Name:name=Interior Wood, Material:object)
```

::: details C++
```cpp
Mesh->SetMaterialByName(TEXT("Interior Wood"), WoodGrain);
```
:::

Cut faces have UVs laid flat on the cut. A tiling or a world-aligned material works best.

## Skinned meshes

Every material of a skinned mesh needs **Used with Skeletal Mesh** in its usage settings, including the interior ones. The same goes for a static mesh you add bones to. Without it, the mesh is drawn with the grey default material.
