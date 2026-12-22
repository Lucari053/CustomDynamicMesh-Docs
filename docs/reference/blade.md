---
outline: [2, 3]
---

# Blade Component

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet Blade Component {#umeshletbladecomponent}

A blade that cuts the meshlet components it is given, along the volume it sweeps as it moves.

C++: `UMeshletBladeComponent`

## Properties {#umeshletbladecomponent-properties}

#### Shape

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Shape** | [Meshlet Blade Kind](./blade#emeshletbladekind) | Box | Geometric cross-section shape of the blade. |
| **Length** | Float | 60.0 | Blade length along local Z axis. Unit: cm. At least 0.02. |
| **Width** | Float | 20.0 | Blade width along local Y axis. Unit: cm. At least 0.02. |
| **Thickness** | Float | 1.0 | Blade kerf thickness along local X axis. Unit: cm. At least 0.002. |
| **Radius** | Float | 10.0 | Outer radius for circular disc blades. Unit: cm. At least 0.01. |
| **Arc** | Float | 1.0 | Fraction of the full circle kept around +Z for circular blades (1.0 = full disc, 0.5 = half disc). From 0.05 to 1.0. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

EMeshletBladeKind Shape = EMeshletBladeKind::Box;
float Length = 60.0f;
float Width = 20.0f;
float Thickness = 1.0f;
float Radius = 10.0f;
float Arc = 1.0f;
```
:::

#### Blade

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Cutting** | Boolean | false | When true, every transform movement sweeps and carves registered targets. |
| **Targets** | [Array of Meshlet Dynamic Mesh Components](./meshlet-component#umeshletcomponent) |  | Meshlet components targeted by this blade. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

bool bCutting = false;
TArray<UMeshletComponent*> Targets;
```
:::

#### Slice

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Slice Through** | Boolean | false | When enabled, fast flat passes exceeding SliceMinSpeed sever targets with an instantaneous zero-kerf planar slice instead of a full volumetric sweep. Falls back to volumetric sweep if slowed, stopped inside, or twisted. Supported for Box and Axe shapes. |
| **Slice Min Speed** | Float | 300.0 | Minimum tip speed (cm/s) required for a pass to trigger an instantaneous planar slice. Unit: CentimetersPerSecond. At least 0.0. |
| **Slice Separates** | Boolean | true | When true, severed islands from a slice-through immediately detach into physics pieces. |
| **Slice Impulse** | Float | 0.0 | Upward speed given to the detached pieces after a slice-through, in cm/s. At least 0.0. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

bool bSliceThrough = false;
float SliceMinSpeed = 300.f;
bool bSliceSeparates = true;
float SliceImpulse = 0.f;
```
:::

#### Performance

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Precision** | Float | 0.2 | How far curved shapes and turning motion may stand from the true curve, in centimeters. Smaller is more exact and slower. Unit: cm. At least 0.001. |
| **Show Every Distance** | Float | 5.0 | Distance swept (cm) between intermediate visual updates while moving (0 = flush only when stopped or exited). Unit: cm. At least 0.0. |
| **Min Show Interval** | Float | 0.05 | Minimum time interval (s) between consecutive GPU visual commits. Unit: s. At least 0.0. |
| **Read Targets at Begin Play** | Boolean | false | When true, preloads edit meshes for all Targets at BeginPlay instead of lazily on proximity. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

float Precision = 0.2f;
float ShowEveryDistance = 5.0f;
float MinShowInterval = 0.05f;
bool bReadTargetsAtBeginPlay = false;
```
:::

#### Debug

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Show in Game** | Boolean | false | Renders the blade's wireframe outline in game (orange idle, red while cutting). |
| **Log** | Boolean | false | Writes what the blade does to the log. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

bool bShowInGame = false;
bool bLog = false;
```
:::

## Events {#umeshletbladecomponent-events}

### On Cut Step {#umeshletbladecomponent-oncutstep}

Fired when an async cut commit becomes visible on Target.

```bp
UMeshletBladeComponent.OnCutStep
```

| Output | Type |
| --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) |

### On Cut At {#umeshletbladecomponent-oncutat}

Fired alongside OnCutStep with wound location, normal, area, and cut material slots.

```bp
UMeshletBladeComponent.OnCutAt
```

| Output | Type |
| --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) |
| **Hit** | [Meshlet Cut Hit](./blade#fmeshletcuthit) |

### On Cut Finished {#umeshletbladecomponent-oncutfinished}

Fired when a cutting stroke ends on Target and its final geometry and collision commit are shown.

```bp
UMeshletBladeComponent.OnCutFinished
```

| Output | Type |
| --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) |

### Flush Now {#flushnow}

Flushes pending cuts to GPU rendering. Set bFinal = false during continuous motion to defer collision rebuilds.

```bp
UMeshletBladeComponent.FlushNow
```

| Input | Type | Description |
| --- | --- | --- |
| **Final** | Boolean | True to update the collision as well. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

void FlushNow(bool bFinal = true);
```
:::

### Reset Targets {#resettargets}

Puts every target back to its original geometry.

```bp
UMeshletBladeComponent.ResetTargets
```

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

void ResetTargets();
```
:::

### Add Target {#addtarget}

Registers Target for cutting; if a stroke is active, immediately sweeps the current step. Returns false if Target is null or already registered.

```bp
UMeshletBladeComponent.AddTarget
```

| Input | Type | Description |
| --- | --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no component, or if it already was a target. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

bool AddTarget(UMeshletComponent* Target);
```
:::

### Remove Target {#removetarget}

Unregisters Target, ending any active stroke and committing its final geometry and collision.

```bp
UMeshletBladeComponent.RemoveTarget
```

| Input | Type | Description |
| --- | --- | --- |
| **Target** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component to change. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if it was not a target. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

bool RemoveTarget(UMeshletComponent* Target);
```
:::

## Meshlet Cut Hit {#fmeshletcuthit}

Where and what a blade step cut.

C++: `FMeshletCutHit`

### Properties {#fmeshletcuthit-properties}

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Location** | Vector | 0, 0, 0 | World-space center of the cut walls laid by this step (middle of the wound). Read only. |
| **Normal** | Vector | 0, 0, 0 | World-space axis normal to the cut faces (unsigned plane direction). Read only. |
| **Area** | Float | 0.0 | Surface area of the cut walls laid by this step in square centimeters. Read only. |
| **Slots** | Array of Names |  | Material slot names cut during this step, ordered from largest to smallest cut area. Read only. |

::: details C++
```cpp
#include "CutPl/MeshletBladeComponent.h"

FVector Location = FVector::ZeroVector;
FVector Normal = FVector::ZeroVector;
float Area = 0.f;
TArray<FName> Slots;
```
:::

## Meshlet Blade Kind {#emeshletbladekind}

The shape of a blade.

C++: `EMeshletBladeKind`

| Value | Description |
| --- | --- |
| **Box** | Thickness X, Width Y, Length Z |
| **Disc** | Radius, Thickness X |
| **Axe** | Width ending along +Z in a circular cutting arc |
