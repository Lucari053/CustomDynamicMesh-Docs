# Quick Start

This page converts a static mesh, dents it where the player clicks, then cuts it with a blade.

## 1. Convert a mesh

1. In the Content Browser, right-click a static or skeletal mesh.
2. Choose **Scripted Asset Actions > Convert to Dynamic Mesh**.

The new asset is created next to the source mesh. Its name is `ML_` followed by the name of the mesh.

<Shot src="/quick-start-convert.png" alt="The right-click menu of a mesh, on Scripted Asset Actions, Convert to Dynamic Mesh">The converter in the right-click menu of a mesh.</Shot>

Open the new asset. If its details show a **Make Cut Ready** button, click it. See [Preparing Assets](./assets) for what it does.

## 2. Place it

Drag the asset from the Content Browser into the level. This creates a **Meshlet Actor**, ready to be traced, edited and cut.

To give it your own logic, put it in a Blueprint instead:

1. Create an Actor Blueprint.
2. Add a **Meshlet Dynamic Mesh Component**.
3. In its details, set **Meshlet Data** to your asset.
4. Set its **Collision Presets** to `BlockAll`, so that traces can hit it.
5. Place the Blueprint in the level.

<Shot src="/quick-start-component.png" alt="A meshlet component in the Blueprint editor, with its asset set in the details">The component in a Blueprint. Meshlet Data, on the right, holds the converted asset, and Collision Presets is set to BlockAll.</Shot>

## 3. Edit it

In your character or player controller, find the mesh under the crosshair. **Start** and **End** come from your camera.

```bp
key = event Left Mouse Button -> Pressed:exec, Released:exec, Key:struct
trace = UMeshletTraceLibrary.MeshletLineTraceByChannel
cast = call Cast To MeshletComponent (Object:object) -> :exec, Cast Failed:exec, As Meshlet Dynamic Mesh Component:object
hit = pure Break Hit Result @3,2 (Hit:struct) -> Impact Point:vector, Impact Normal:vector, Hit Component:object
key > trace > cast
trace.Out Hit > hit.Hit
hit.Hit Component > cast.Object
```

Then select the triangles around the hit, and push them in. **Offset** is the impact normal multiplied by `-3`.

```bp
cast = call Cast To MeshletComponent @1,1 (Object:object) -> :exec, Cast Failed:exec, As Meshlet Dynamic Mesh Component:object
point = get @1,2 -> Impact Point:vector
sphere = UMeshletComponent.OverlapSphere @2,1 Radius=15.0
normal = pure Multiply @2,2 (Impact Normal:vector, B:float=-3.0) -> Return Value:vector
move = UMeshletTriangleArray.TranslateVertices @3,1
cast > sphere
cast.As Meshlet Dynamic Mesh Component > sphere.Target
point.Impact Point > sphere.Center
sphere > move
sphere.Return Value > move.Target
normal.Return Value > move.Offset
```

Play, and click on the mesh. Each click dents it, and its collision follows.

::: details C++
```cpp
FHitResult Hit;
if (UMeshletTraceLibrary::LineTrace(GetWorld(), Hit, Start, End, ECC_Visibility, FCollisionQueryParams()))
    if (UMeshletComponent* Mesh = Cast<UMeshletComponent>(Hit.GetComponent()))
        Mesh->OverlapSphere(Hit.ImpactPoint, 15.f)->TranslateVertices(Hit.ImpactNormal * -3.f);
```
:::

## 4. Cut it

1. Add a **Meshlet Blade Component** to the actor that cuts. Turn on **Show in Game** to see its outline.
2. Give it the mesh to cut, and turn **Cutting** on.

```bp
start = event Start Cutting @1,1 -> Mesh:object
blade = get @1,2 -> Meshlet Blade:object
add = UMeshletBladeComponent.AddTarget @2,1
on = call SET @3,1 (Cutting:bool=true, Target:object) -> Cutting:bool
start > add > on
start.Mesh > add.Target#2
blade.Meshlet Blade > add.Target
blade.Meshlet Blade > on.Target
```

3. Move the actor through the mesh. The cut follows the blade, a little more on each frame.
4. When the blade leaves the mesh, separate what no longer holds together:

```bp
done = UMeshletBladeComponent.OnCutFinished
split = UMeshletSeparateAsync.SeparatePiecesAsync
done > split
done.Target > split.Component
```

Each detached part becomes a new component, and falls with physics.

::: details C++
```cpp
void AMyTool::StartCutting(UMeshletComponent* Mesh)
{
    Blade->OnCutFinished.AddUniqueDynamic(this, &AMyTool::OnCutFinished);
    Blade->AddTarget(Mesh);
    Blade->bCutting = true;
}

void AMyTool::OnCutFinished(UMeshletComponent* Target)
{
    Target->SeparatePieces();
}
```
:::

## Next steps

- [Editing Geometry](./editing): everything you can do with a selection of triangles.
- [Incremental Cut](./blade): the settings of the blade.
- [Materials](./materials): give the cut faces their own material.
