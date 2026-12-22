---
outline: [2, 3]
---

# Crowd

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet Crowd Subsystem {#umeshletcrowdsubsystem}

Ranks the meshlet components that joined the crowd (bJoinCrowd) and gives each one its band. The budget goes by rank.

C++: `UMeshletCrowdSubsystem`

### Set Config {#setconfig}

Replaces this world's crowd configuration, applied to every member at once.

```bp
UMeshletCrowdSubsystem.SetConfig
```

| Input | Type | Description |
| --- | --- | --- |
| **In Config** | [Meshlet Crowd Config](./crowd#fmeshletcrowdconfig) | The settings to use in this world. |

::: details C++
```cpp
#include "Components/MeshletCrowd.h"

void SetConfig(const FMeshletCrowdConfig& InConfig);
```
:::

### Get Config {#getconfig}

This world's crowd configuration.

```bp
UMeshletCrowdSubsystem.GetConfig
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Crowd Config](./crowd#fmeshletcrowdconfig) | The settings in use. |

::: details C++
```cpp
#include "Components/MeshletCrowd.h"

FMeshletCrowdConfig GetConfig();
```
:::

### Get Member Count {#getmembercount}

Members in the crowd.

```bp
UMeshletCrowdSubsystem.GetMemberCount
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The number of components in the crowd. |

::: details C++
```cpp
#include "Components/MeshletCrowd.h"

int32 GetMemberCount();
```
:::

### Get Band Member Count {#getbandmembercount}

Members the last ranking put in a band.

```bp
UMeshletCrowdSubsystem.GetBandMemberCount
```

| Input | Type | Description |
| --- | --- | --- |
| **Band** | Integer | Index of the band, from 0. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The number of members in the band. |

::: details C++
```cpp
#include "Components/MeshletCrowd.h"

int32 GetBandMemberCount(int32 Band);
```
:::

## Meshlet Crowd Config {#fmeshletcrowdconfig}

How a world ranks its crowd and what each band costs.

C++: `FMeshletCrowdConfig`

### Properties {#fmeshletcrowdconfig-properties}

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Enabled** | Boolean | true | False runs every member at full rate. |
| **Bands** | [Array of Meshlet Crowd Bands](./crowd#fmeshletcrowdband) |  | The bands the members fill in order, nearest first. The last one takes everyone left. |
| **Full Rate Distance** | Float | 600.0 | A member closer than this (cm) is always in the first band. At least 0. |
| **Hidden Distance Scale** | Float | 3.0 | Distance factor of a member not drawn lately (behind the camera or hidden). At least 1. |
| **Rank Interval** | Float | 0.25 | Seconds between two rankings. At least 0.02. |
| **Hidden Rate** | Float | 5.0 | Updates a second of a member not drawn for a quarter of a second and further than FullRateDistance. It keeps root motion, but its bones are not posed until it is seen again. 0 = out of view changes nothing. At least 0. |
| **Max Updates Per Frame** | Integer | 100 | Throttled members updated per frame at most, on average. Past it every band slows down by the same factor, so a slow frame does not make the next one slower. 0 = no limit. At least 0. |
| **Throttle Owner Movement** | Boolean | true | True = the owner's movement component ticks at its member's rate, ex: root motion needs to keep its pace. |

::: details C++
```cpp
#include "Components/MeshletCrowd.h"

bool bEnabled = true;
TArray<FMeshletCrowdBand> Bands;
float FullRateDistance = 600.f;
float HiddenDistanceScale = 3.f;
float RankInterval = 0.25f;
float HiddenRate = 5.f;
int32 MaxUpdatesPerFrame = 100;
bool bThrottleOwnerMovement = true;
```
:::

## Meshlet Crowd Band {#fmeshletcrowdband}

One band of a crowd. The members ranked nearest the camera fill the bands in order.

C++: `FMeshletCrowdBand`

### Properties {#fmeshletcrowdband-properties}

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Count** | Integer | 0 | Members at most in this band, 0 = no limit. At least 0. |
| **Max Distance** | Float | 0.0 | A member further than this (cm, distance scaled when not drawn lately) goes to a later band. 0 = any distance. At least 0. |
| **Rate** | Float | 0.0 | Pose and animation updates per second in this band. 0 = every frame. At least 0. |
| **Lod Scale** | Float | 1.0 | Multiplies the LOD screen error (r.Meshlet.LodPixels). 2 draws about half the triangles of 1 at the same distance. At least 0.1. |
| **Cast Shadow** | Boolean | true | False turns the member's shadow off in this band. |
| **Bodies** | [Meshlet Crowd Bodies](./crowd#emeshletcrowdbodies) | Bones | What the bone bodies do in this band. |

::: details C++
```cpp
#include "Components/MeshletCrowd.h"

int32 Count = 0;
float MaxDistance = 0.f;
float Rate = 0.f;
float LodScale = 1.f;
bool bCastShadow = true;
EMeshletCrowdBodies Bodies = EMeshletCrowdBodies::Bones;
```
:::

## Meshlet Crowd Bodies {#emeshletcrowdbodies}

What the bone bodies of a crowd member do in a band.

C++: `EMeshletCrowdBodies`

| Value | Description |
| --- | --- |
| **Bones** | The bodies follow the bones at the band's rate. |
| **None** | The bodies leave collision and stay still, traces and physics go through the member. They come back posed in a band with bones. |
