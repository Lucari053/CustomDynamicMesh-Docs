# Incremental Cut

A **Meshlet Blade Component** cuts what it passes through. On each frame, it takes out the volume it swept since the last one, turns included. The player can stop, go back or change direction at any time.

## Set it up

1. Add a **Meshlet Blade Component** to your actor.
2. Pick a **Shape** and its size. The thickness is on local X, the width on Y and the length on Z.
3. Turn on **Show in Game** to see its outline: orange when idle, red when cutting.
4. Call **Add Target** with each component it may cut. The blade cuts nothing else.
5. Turn **Cutting** on for as long as it should cut.

<Shot src="/blade-setup.png" alt="A blade component in the Blueprint editor, with its outline and its details">A blade with the Axe shape. The component is at its center, and the outline shows the exact volume that cuts. Its cut events are listed under Events.</Shot>

The blade has its own overlap events, on its exact shape. **On Component Begin Overlap** of the blade is a simple way to find targets:

```bp
over = event On Component Begin Overlap -> Other Actor:object, Other Comp:object
cast = call Cast To MeshletComponent (Object:object) -> :exec, Cast Failed:exec, As Meshlet Dynamic Mesh Component:object
add = UMeshletBladeComponent.AddTarget
over > cast > add
over.Other Comp > cast.Object
blade = get @2,2 -> Meshlet Blade:object
blade.Meshlet Blade > add.Target
cast.As Meshlet Dynamic Mesh Component > add.Target#2
```

::: details C++
```cpp
void AMyTool::OnOverlap(UPrimitiveComponent* Self, AActor* Other, UPrimitiveComponent* OtherComp,
    int32 BodyIndex, bool bFromSweep, const FHitResult& Sweep)
{
    if (UMeshletComponent* Mesh = Cast<UMeshletComponent>(OtherComp)) Blade->AddTarget(Mesh);
}
```
:::

The mesh needs **Generate Overlap Events** on. A fast blade does not miss a mesh it crosses between two frames.

::: warning Add targets early
A target added in the blade's own **Begin Overlap** is cut from its surface. If you add it later, when the blade is already inside, the matter crossed before that stays, and a thin lip can remain at the start of the cut.
:::

## Moving meshes

The blade cuts along its motion relative to the mesh. A mesh that falls on a still blade, or runs into it, is cut the same way. When neither moves, nothing is cut. A mesh that moves more than 10 m in one frame counts as teleported, and is not cut on the way.

## Separate the pieces

An incremental cut never separates on its own. Bind **On Cut Finished**, and separate the target it gives you.

```bp
done = UMeshletBladeComponent.OnCutFinished
split = UMeshletSeparateAsync.SeparatePiecesAsync
done > split
done.Target > split.Component
```

## Events

| Event | When |
| --- | --- |
| **On Cut Step** | A new part of the cut is on screen. |
| **On Cut At** | The same moment, with the location, direction, area and material slots of the cut. Use it to place effects. |
| **On Cut Finished** | The blade has left the target, and the mesh and collision are up to date. |

## Fast passes

A very fast blade crosses a mesh in a few frames. Turn on **Slice Through** to turn a fast, flat pass into an [instant slice](./slices), with no groove. A slow or twisted pass stays an incremental cut. It works with the Box and Axe shapes.

- **Slice Min Speed** is the average tip speed a pass needs, in cm/s.
- **Slice Separates** splits the target right away.
- **Slice Impulse** is the upward speed given to the pieces.

A pass needs several frames in the same plane to count as flat. If fast passes sometimes leave a groove instead of a slice:

- Preload the effects and sounds of the hit, so that no long frame happens during the pass.
- Make the blade tick after what moves it.

## Tuning

| Setting | Effect |
| --- | --- |
| **Precision** | How closely curved motion is followed, in cm. Larger is faster and coarser. |
| **Show Every Distance** | How far the blade moves between two updates of the image. |
| **Min Show Interval** | The least time between two updates. |
| **Read Targets at Begin Play** | Loads the targets at the start, instead of when the blade comes near. |

All settings are in the [Blade reference](../reference/blade).
