---
outline: [2, 3]
---

# Line Trace

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet Trace Library {#umeshlettracelibrary}

Line traces that hit meshlet components on their drawn triangles, where the traces of the engine hit their collision. A skinned component is hit on the bodies of its physics asset, unless Trace Complex is on.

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
| **Trace Complex** | Boolean | On a skinned meshlet component: true to test its triangles, false to test the bodies of its physics asset. A static one is always tested on its triangles. On anything else: tests its complex collision, as in the engine. |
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
| **Out Meshlet Hit** | [Meshlet Hit Result](./trace#fmeshlethitresult) | The triangle that was hit, when the trace met triangles. Its Hit value is false otherwise. |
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

### Multi Meshlet Line Trace By Channel {#meshletlinetracemultibychannel}

Line trace that meets meshlet components on their drawn triangles and everything else as the engine's. Returns what it overlaps on its way, then the first hit that blocks it.

```bp
UMeshletTraceLibrary.MeshletLineTraceMultiByChannel
```

| Input | Type | Description |
| --- | --- | --- |
| **Start** | Vector | Start of the line, in world space. |
| **End** | Vector | End of the line, in world space. |
| **Trace Channel** | Trace Type Query | Only components that respond to this channel are hit. |
| **Trace Complex** | Boolean | On a skinned meshlet component: true to test its triangles, false to test the bodies of its physics asset. A static one is always tested on its triangles. On anything else: tests its complex collision, as in the engine. |
| **Actors to Ignore** | Array of Actors | Actors the line goes through. |
| **Draw Debug Type** | Draw Debug Trace | Draws the line, for debugging. |
| **Ignore Self** | Boolean | Ignores the actor that calls the node. |
| **Trace Color** | Linear Color | Color of the debug line. |
| **Trace Hit Color** | Linear Color | Color of the debug line past the hit. |
| **Draw Time** | Float | How long the debug line stays, in seconds. |
| **Thickness** | Float | Thickness of the debug line. |

| Output | Type | Description |
| --- | --- | --- |
| **Out Hits** | Array of Hit Results | The hits, as the engine gives them. A meshlet component gives one on its triangles. A skinned one gives one per body when Trace Complex is off. |
| **Out Meshlet Hits** | [Array of Meshlet Hit Results](./trace#fmeshlethitresult) | The triangle of each hit, at the same index as Out Hits. Its Hit value is false when the hit is not on a triangle of a meshlet component. |
| **Return Value** | Boolean | True if something blocked the trace. |

::: details C++
```cpp
#include "Physics/MeshletTrace.h"

static bool MeshletLineTraceMultiByChannel(
    const FVector Start,
    const FVector End,
    ETraceTypeQuery TraceChannel,
    bool bTraceComplex,
    const TArray<AActor*>& ActorsToIgnore,
    EDrawDebugTrace::Type DrawDebugType,
    TArray<FHitResult>& OutHits,
    TArray<FMeshletHitResult>& OutMeshletHits,
    bool bIgnoreSelf = true,
    FLinearColor TraceColor = FLinearColor::Red,
    FLinearColor TraceHitColor = FLinearColor::Green,
    float DrawTime = 5.0f,
    float Thickness = 0.0f);
```
:::

### Meshlet Line Trace For Objects {#meshletlinetraceforobjects}

Line trace that meets meshlet components on their drawn triangles and everything else as the engine's. Returns the nearest.

```bp
UMeshletTraceLibrary.MeshletLineTraceForObjects
```

| Input | Type | Description |
| --- | --- | --- |
| **Start** | Vector | Start of the line, in world space. |
| **End** | Vector | End of the line, in world space. |
| **Object Types** | Array of Enum as Byte< EObject Type Query>s | Only components of these types are hit, whatever they respond. |
| **Trace Complex** | Boolean | On a skinned meshlet component: true to test its triangles, false to test the bodies of its physics asset. A static one is always tested on its triangles. On anything else: tests its complex collision, as in the engine. |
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
| **Out Meshlet Hit** | [Meshlet Hit Result](./trace#fmeshlethitresult) | The triangle that was hit, when the trace met triangles. Its Hit value is false otherwise. |
| **Return Value** | Boolean | True if something was hit. |

::: details C++
```cpp
#include "Physics/MeshletTrace.h"

static bool MeshletLineTraceForObjects(
    const FVector Start,
    const FVector End,
    const TArray<TEnumAsByte<EObjectTypeQuery>>& ObjectTypes,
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

### Multi Meshlet Line Trace For Objects {#meshletlinetracemultiforobjects}

Line trace that meets meshlet components on their drawn triangles and everything else as the engine's. Returns all of them, nearest first.

```bp
UMeshletTraceLibrary.MeshletLineTraceMultiForObjects
```

| Input | Type | Description |
| --- | --- | --- |
| **Start** | Vector | Start of the line, in world space. |
| **End** | Vector | End of the line, in world space. |
| **Object Types** | Array of Enum as Byte< EObject Type Query>s | Only components of these types are hit, whatever they respond. |
| **Trace Complex** | Boolean | On a skinned meshlet component: true to test its triangles, false to test the bodies of its physics asset. A static one is always tested on its triangles. On anything else: tests its complex collision, as in the engine. |
| **Actors to Ignore** | Array of Actors | Actors the line goes through. |
| **Draw Debug Type** | Draw Debug Trace | Draws the line, for debugging. |
| **Ignore Self** | Boolean | Ignores the actor that calls the node. |
| **Trace Color** | Linear Color | Color of the debug line. |
| **Trace Hit Color** | Linear Color | Color of the debug line past the hit. |
| **Draw Time** | Float | How long the debug line stays, in seconds. |
| **Thickness** | Float | Thickness of the debug line. |

| Output | Type | Description |
| --- | --- | --- |
| **Out Hits** | Array of Hit Results | The hits, as the engine gives them. A meshlet component gives one on its triangles. A skinned one gives one per body when Trace Complex is off. |
| **Out Meshlet Hits** | [Array of Meshlet Hit Results](./trace#fmeshlethitresult) | The triangle of each hit, at the same index as Out Hits. Its Hit value is false when the hit is not on a triangle of a meshlet component. |
| **Return Value** | Boolean | True if something was hit. |

::: details C++
```cpp
#include "Physics/MeshletTrace.h"

static bool MeshletLineTraceMultiForObjects(
    const FVector Start,
    const FVector End,
    const TArray<TEnumAsByte<EObjectTypeQuery>>& ObjectTypes,
    bool bTraceComplex,
    const TArray<AActor*>& ActorsToIgnore,
    EDrawDebugTrace::Type DrawDebugType,
    TArray<FHitResult>& OutHits,
    TArray<FMeshletHitResult>& OutMeshletHits,
    bool bIgnoreSelf = true,
    FLinearColor TraceColor = FLinearColor::Red,
    FLinearColor TraceHitColor = FLinearColor::Green,
    float DrawTime = 5.0f,
    float Thickness = 0.0f);
```
:::

### Meshlet Line Trace By Profile {#meshletlinetracebyprofile}

Line trace that meets meshlet components on their drawn triangles and everything else as the engine's. Returns the nearest.

```bp
UMeshletTraceLibrary.MeshletLineTraceByProfile
```

| Input | Type | Description |
| --- | --- | --- |
| **Start** | Vector | Start of the line, in world space. |
| **End** | Vector | End of the line, in world space. |
| **Profile Name** | Name | Collision profile the trace takes its channel and its responses from. |
| **Trace Complex** | Boolean | On a skinned meshlet component: true to test its triangles, false to test the bodies of its physics asset. A static one is always tested on its triangles. On anything else: tests its complex collision, as in the engine. |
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
| **Out Meshlet Hit** | [Meshlet Hit Result](./trace#fmeshlethitresult) | The triangle that was hit, when the trace met triangles. Its Hit value is false otherwise. |
| **Return Value** | Boolean | True if something was hit. |

::: details C++
```cpp
#include "Physics/MeshletTrace.h"

static bool MeshletLineTraceByProfile(
    const FVector Start,
    const FVector End,
    FName ProfileName,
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

### Multi Meshlet Line Trace By Profile {#meshletlinetracemultibyprofile}

Line trace that meets meshlet components on their drawn triangles and everything else as the engine's. Returns what it overlaps on its way, then the first hit that blocks it.

```bp
UMeshletTraceLibrary.MeshletLineTraceMultiByProfile
```

| Input | Type | Description |
| --- | --- | --- |
| **Start** | Vector | Start of the line, in world space. |
| **End** | Vector | End of the line, in world space. |
| **Profile Name** | Name | Collision profile the trace takes its channel and its responses from. |
| **Trace Complex** | Boolean | On a skinned meshlet component: true to test its triangles, false to test the bodies of its physics asset. A static one is always tested on its triangles. On anything else: tests its complex collision, as in the engine. |
| **Actors to Ignore** | Array of Actors | Actors the line goes through. |
| **Draw Debug Type** | Draw Debug Trace | Draws the line, for debugging. |
| **Ignore Self** | Boolean | Ignores the actor that calls the node. |
| **Trace Color** | Linear Color | Color of the debug line. |
| **Trace Hit Color** | Linear Color | Color of the debug line past the hit. |
| **Draw Time** | Float | How long the debug line stays, in seconds. |
| **Thickness** | Float | Thickness of the debug line. |

| Output | Type | Description |
| --- | --- | --- |
| **Out Hits** | Array of Hit Results | The hits, as the engine gives them. A meshlet component gives one on its triangles. A skinned one gives one per body when Trace Complex is off. |
| **Out Meshlet Hits** | [Array of Meshlet Hit Results](./trace#fmeshlethitresult) | The triangle of each hit, at the same index as Out Hits. Its Hit value is false when the hit is not on a triangle of a meshlet component. |
| **Return Value** | Boolean | True if something blocked the trace. |

::: details C++
```cpp
#include "Physics/MeshletTrace.h"

static bool MeshletLineTraceMultiByProfile(
    const FVector Start,
    const FVector End,
    FName ProfileName,
    bool bTraceComplex,
    const TArray<AActor*>& ActorsToIgnore,
    EDrawDebugTrace::Type DrawDebugType,
    TArray<FHitResult>& OutHits,
    TArray<FMeshletHitResult>& OutMeshletHits,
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
