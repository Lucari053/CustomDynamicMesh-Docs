---
outline: [2, 3]
---

# Line Trace

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet Trace Library {#umeshlettracelibrary}

Line traces that hit meshlet components on their drawn triangles.

C++: `UMeshletTraceLibrary`

### Meshlet Line Trace By Channel {#meshletlinetracebychannel}

Line trace that meets meshlet components on their drawn triangles and everything else as Line Trace By Channel

```bp
UMeshletTraceLibrary.MeshletLineTraceByChannel
```

| Input | Type | Description |
| --- | --- | --- |
| **Start** | Vector | Start of the line, in world space. |
| **End** | Vector | End of the line, in world space. |
| **Trace Channel** | Trace Type Query | Only components that block this channel are hit. |
| **Trace Complex** | Boolean | For components that are not meshlets: tests their complex collision. |
| **Actors to Ignore** | Array of Actors | Actors the line goes through. |
| **Draw Debug Type** | Draw Debug Trace | Draws the line, for debugging. |
| **Ignore Self** | Boolean | Ignores the actor that calls the node. |
| **Trace Color** | Linear Color | Color of the debug line. |
| **Trace Hit Color** | Linear Color | Color of the debug line past the hit. |
| **Draw Time** | Float | How long the debug line stays, in seconds. |
| **Thickness** | Float | Thickness of the debug line. |

| Output | Type | Description |
| --- | --- | --- |
| **Out Hit** | Hit Result | The hit, as the engine gives it. |
| **Out Meshlet Hit** | [Meshlet Hit Result](./trace#fmeshlethitresult) | More about the hit when it is on a meshlet component. Its Hit value is false otherwise. |
| **Return Value** | Boolean | True if something was hit. |

::: details C++
```cpp
#include "Physics/MeshletTrace.h"

static bool MeshletLineTraceByChannel(
    const FVector Start,
    const FVector End,
    ETraceTypeQuery TraceChannel,
    bool bTraceComplex,
    const TArray<AActor*>& ActorsToIgnore,
    EDrawDebugTrace::Type DrawDebugType,
    FHitResult& OutHit,
    FMeshletHitResult& OutMeshletHit,
    bool bIgnoreSelf = true,
    FLinearColor TraceColor = FLinearColor::Red,
    FLinearColor TraceHitColor = FLinearColor::Green,
    float DrawTime = 5.0f,
    float Thickness = 0.0f);
```
:::

## Meshlet Hit Result {#fmeshlethitresult}

Hit result structure returned by meshlet spatial raycasts and geometric queries.

C++: `FMeshletHitResult`

### Properties {#fmeshlethitresult-properties}

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Meshlet Idx** | Integer | -1 | Index of the intersected meshlet. Read only. |
| **Triangle Idx** | Integer | -1 | ID of the triangle, as the component's functions take it. Read only. |
| **Position** | Vector | 0, 0, 0 | World-space impact position. Read only. |
| **Normal** | Vector | 0, 0, 0 | Surface normal at the impact point. Read only. |
| **Distance** | Float | 0.0 | Distance from ray origin to impact position. Read only. |
| **Hit** | Boolean | false | True if a valid intersection was detected. Read only. |

::: details C++
```cpp
#include "Spatial/FMeshletBVH4.h"

int32 MeshletIdx = -1;
int32 TriangleIdx = -1;
FVector Position = FVector::ZeroVector;
FVector Normal = FVector::ZeroVector;
float Distance = 0.0f;
bool bHit = false;
```
:::
