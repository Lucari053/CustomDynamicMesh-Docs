---
outline: [2, 3]
---

# Meshlet Component

<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->

## Meshlet Dynamic Mesh Component {#umeshletcomponent}

Draws a meshlet asset and holds the edits of this instance: cuts, booleans, vertices, bones, collision.

C++: `UMeshletComponent`

## Properties {#umeshletcomponent-properties}

#### Asset

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Meshlet Data** | [Meshlet Data Asset](./data-asset#umeshletdataasset) |  | The baked meshlet data asset driving this component's base geometry and GPU clusters. Read only. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

UMeshletDataAsset* MeshletData;
```
:::

#### LOD

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Base Mesh Pixels** | Float | 32.0 | Screen-space pixel threshold for LOD switching. If the projected screen size of an edited mesh falls below this threshold, it draws its base mesh for performance. At least 0.0. |
| **Lod Scale** | Float | 1.0 | Multiplies the LOD screen error of this instance (r.Meshlet.LodPixels). 2 draws about half the triangles of 1. At least 0.1. Read only. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

float BaseMeshPixels = 32.f;
float LodScale = 1.f;
```
:::

#### Collision

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Collision Precision** | Float | 5.0 | Distance tolerance in centimeters before the nearest collision convex expands to hold newly added geometry. At least 0.0. |
| **Bodies on Bones** | Boolean | true | If true, creates individual kinematic collision bodies following each bone according to the physics asset. If false, uses a single unified body at rest. Details panel only, not in Blueprint graphs. |
| **Skin Physics Asset** | Physics Asset |  | Optional physics asset for skinned collision. If null, automatically uses the pose mesh's physics asset. Read only. |
| **Max Convexes Per Body** | Integer | 32 | Maximum number of convex hulls allowed per physics body. If complex edits require more, remaining hulls are merged to preserve performance. From 1 to 1024. |
| **Reattach Children to Pieces** | Boolean | true | If true, what is attached to this component goes with the piece its place is cut off with, on the same socket or a bone. Goes to the piece whose matter is nearest to it, or stays. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

float CollisionPrecision = 5.f;
bool bBodiesOnBones = true;
UPhysicsAsset* SkinPhysicsAsset;
int32 MaxConvexesPerBody = 32;
bool bReattachChildrenToPieces = true;
```
:::

#### Nested Matter

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Nested Slots** | [Array of Meshlet Nested Slots](./types#fmeshletnestedslot) |  | Slots whose matter lies inside another slot's, each a closed shell of its own. A cut or a hole keeps each piece of them with the piece of matter around it. Empty = the asset's list. Both empty = every shell separates on its own. Read only. |
| **Locked Slots** | Array of Names |  | Slots that no cut changes. Read only. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

TArray<FMeshletNestedSlot> NestedSlots;
TArray<FName> LockedSlots;
```
:::

#### Skin

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Anim Class** | Anim Instance Class |  | Animation blueprint class driving the internal pose mesh for skinned instances. Read only. |
| **Apply Root Motion** | Boolean | true | If true, the root motion the animation blueprint extracts (Root Motion Mode on the anim blueprint) moves the owner. A character hands it to its movement component, any other actor is moved by it directly. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

TSubclassOf<UAnimInstance> AnimClass;
bool bApplyRootMotion = true;
```
:::

#### Crowd

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| **Join Crowd** | Boolean | false | If true, the component joins its world's crowd (Project Settings &gt; Plugins &gt; Meshlet Crowd). Read only. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool bJoinCrowd = false;
```
:::

## Events {#umeshletcomponent-events}

### On Constraint Broken {#umeshletcomponent-onconstraintbroken}

Broadcast when a joint breaks, past its break threshold or because a cut took one of its bodies.

```bp
UMeshletComponent.OnConstraintBroken
```

| Output | Type |
| --- | --- |
| **Joint** | Name |
| **Child Bone** | Name |
| **Parent Bone** | Name |

### On Pieces Separated {#umeshletcomponent-onpiecesseparated}

Event broadcast when asynchronous island separation completes, providing references to the newly spawned components.

```bp
UMeshletComponent.OnPiecesSeparated
```

| Output | Type |
| --- | --- |
| **Pieces** | [Array of Meshlet Dynamic Mesh Components](./meshlet-component#umeshletcomponent) |

## LOD {#umeshletcomponent-lod}

### Set Lod Scale {#setlodscale}

Sets LodScale and selects the LOD again at once.

```bp
UMeshletComponent.SetLodScale
```

| Input | Type | Description |
| --- | --- | --- |
| **Scale** | Float | 1 is the normal detail. Higher draws fewer triangles. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void SetLodScale(float Scale);
```
:::

## Nested Matter {#umeshletcomponent-nested-matter}

### Set Nested Slots {#setnestedslots}

Sets the nested slots, from the next separation on.

```bp
UMeshletComponent.SetNestedSlots
```

| Input | Type | Description |
| --- | --- | --- |
| **Slots** | [Array of Meshlet Nested Slots](./types#fmeshletnestedslot) | The pairs of slots, inner and outer. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void SetNestedSlots(const TArray<FMeshletNestedSlot>& Slots);
```
:::

### Set Slot Locked {#setslotlocked}

Locks or unlocks a slot for next cut.

```bp
UMeshletComponent.SetSlotLocked
```

| Input | Type | Description |
| --- | --- | --- |
| **Slot** | Name | Name of a material slot of the asset. |
| **Locked** | Boolean | True to keep the slot from being cut. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void SetSlotLocked(FName Slot, bool bLocked);
```
:::

### Is Slot Locked {#isslotlocked}

Whether a slot is locked.

```bp
UMeshletComponent.IsSlotLocked
```

| Input | Type | Description |
| --- | --- | --- |
| **Slot** | Name | Name of a material slot of the asset. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the slot is never cut. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsSlotLocked(FName Slot);
```
:::

## Crowd {#umeshletcomponent-crowd}

### Set Join Crowd {#setjoincrowd}

Joins or leaves the world's crowd.

```bp
UMeshletComponent.SetJoinCrowd
```

| Input | Type | Description |
| --- | --- | --- |
| **Join** | Boolean | True to let the crowd system manage this component. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void SetJoinCrowd(bool bJoin);
```
:::

### Get Crowd Band {#getcrowdband}

The crowd band this component is in, -1 when it runs at full rate.

```bp
UMeshletComponent.GetCrowdBand
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | Index of the band, from 0. -1 when the component updates at full rate. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

int32 GetCrowdBand();
```
:::

## Skin {#umeshletcomponent-skin}

### Set Pose Source {#setposesource}

Poses the component from another skeletal mesh component, such as a character's mesh, instead of its own hidden one.

```bp
UMeshletComponent.SetPoseSource
```

| Input | Type | Description |
| --- | --- | --- |
| **Source** | Skeletal Mesh Component | Target skeletal mesh component providing bone transforms. Pass null to revert to internal leader. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void SetPoseSource(USkeletalMeshComponent* Source);
```
:::

### Get Pose Component {#getposecomponent}

Returns the skeletal mesh component currently providing the animation pose.

```bp
UMeshletComponent.GetPoseComponent
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Skeletal Mesh Component | The hidden skeletal mesh component that plays the animation, or none. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

USkeletalMeshComponent* GetPoseComponent();
```
:::

### Is Skinned {#isskinned}

Return True if this instance is skinned (weights or bones added at runtime)

```bp
UMeshletComponent.IsSkinned
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the mesh follows bones. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsSkinned();
```
:::

### Is Bone Cut {#isbonecut}

True if a cut destroyed this bone, no vertex of this mesh or piece is left on it.

```bp
UMeshletComponent.IsBoneCut
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone was in this mesh and no part of it follows that bone any more. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsBoneCut(FName Bone);
```
:::

### Get Skin Bones {#getskinbones}

Returns the list of all bone names used by the mesh skin.

```bp
UMeshletComponent.GetSkinBones
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Array of Names | Array of unique bone names. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

TArray<FName> GetSkinBones();
```
:::

### Get Vertex Weights {#getvertexweights}

Returns the bone influences affecting a specific vertex.

```bp
UMeshletComponent.GetVertexWeights
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique identifier of the vertex. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Array of Meshlet Bone Weights](./types#fmeshletboneweight) | Array of up to 4 bone weights normalized so their sum equals 1.0. Empty if the vertex is unweighted. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

TArray<FMeshletBoneWeight> GetVertexWeights(int32 VertexID);
```
:::

### Get Triangle Weights {#gettriangleweights}

Returns the bone influences of a triangle at a point, its 3 vertices weights blended by the point's barycentric coordinates.

```bp
UMeshletComponent.GetTriangleWeights
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | Unique identifier of the triangle. |
| **Point** | Vector | Point on the triangle as drawn (like hit location). |
| **Space** | [Meshlet Space](./types#emeshletspace) | Space of Point. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Array of Meshlet Bone Weights](./types#fmeshletboneweight) | Bone weights summing to 1.0, strongest first. Empty if the triangle is invalid or unweighted. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

TArray<FMeshletBoneWeight> GetTriangleWeights(
    int32 TriangleID,
    FVector Point,
    EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Get Triangle Bone {#gettrianglebone}

Returns the bone a triangle belongs to the most at a point (first entry of GetTriangleWeights).

```bp
UMeshletComponent.GetTriangleBone
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | Unique identifier of the triangle. |
| **Point** | Vector | Point on the triangle as drawn (like hit location). |
| **Space** | [Meshlet Space](./types#emeshletspace) | Space of Point. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Name | Bone name, None if the triangle is invalid or unweighted. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

FName GetTriangleBone(int32 TriangleID, FVector Point, EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Set Vertex Weights {#setvertexweights}

Replaces all bone influences on a vertex. Keeps the 4 strongest weights and normalizes their sum to 1.0.

```bp
UMeshletComponent.SetVertexWeights
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique identifier of the vertex. |
| **Weights** | [Array of Meshlet Bone Weights](./types#fmeshletboneweight) | New bone weight influences. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the weights were successfully updated, false if the vertex was invalid or no change occurred. |

> Call CommitGeometry() once a batch of weight edits is complete to update the GPU skinning buffers.

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetVertexWeights(int32 VertexID, const TArray<FMeshletBoneWeight>& Weights);
```
:::

### Set Vertex Bone Weight {#setvertexboneweight}

Sets the weight share of a specific bone on a vertex, scaling the remaining bones proportionally.

```bp
UMeshletComponent.SetVertexBoneWeight
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique identifier of the vertex. |
| **Bone** | Name | Target bone name. |
| **Weight** | Float | Normalized influence value between 0.0 and 1.0. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone weight was successfully updated. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetVertexBoneWeight(int32 VertexID, FName Bone, float Weight);
```
:::

### Add Vertex Bone Weight {#addvertexboneweight}

Adds a delta offset to a bone's weight influence on a vertex.

```bp
UMeshletComponent.AddVertexBoneWeight
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique identifier of the vertex. |
| **Bone** | Name | Target bone name. |
| **Weight** | Float | Delta weight offset. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone weight was successfully updated. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool AddVertexBoneWeight(int32 VertexID, FName Bone, float Weight);
```
:::

### Remove Vertex Bone {#removevertexbone}

Removes a bone's influence from a vertex, redistributing its share among the remaining bones.

```bp
UMeshletComponent.RemoveVertexBone
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique identifier of the vertex. |
| **Bone** | Name | Target bone name to remove. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone was removed. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool RemoveVertexBone(int32 VertexID, FName Bone);
```
:::

## Ragdoll {#umeshletcomponent-ragdoll}

### Set Ragdoll {#setragdoll}

Turns the whole skinned mesh into a ragdoll, or back to its animation at once. The physics asset's bodies simulate, held by its joints, starting with the velocity the animation gave. The hidden pose leader stops animating while every body simulates at full blend weight.

```bp
UMeshletComponent.SetRagdoll
```

| Input | Type | Description |
| --- | --- | --- |
| **Enable** | Boolean | True to start the ragdoll, false to go back to the animation (see BlendOutRagdoll for a blend). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the mesh is a ragdoll after the call when bEnable, or no longer one when !bEnable. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetRagdoll(bool bEnable);
```
:::

### Set Ragdoll Below {#setragdollbelow}

Turns the bodies of a bone and of the bones below it into a ragdoll, or gives them back to the animation. The rest of the mesh keeps animating. The mesh is a ragdoll while one body simulates, SetRagdoll(false) or BlendOutRagdoll ends it whole.

```bp
UMeshletComponent.SetRagdollBelow
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Bone of the pose source, None for every body. |
| **Simulate** | Boolean | True to simulate them, false to have them follow the animation again. |
| **Include Self** | Boolean | True to include the body of Bone itself. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if no body of the physics asset lies on these bones. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetRagdollBelow(FName Bone, bool bSimulate, bool bIncludeSelf = true);
```
:::

### Set Ragdoll Blend Weight {#setragdollblendweight}

How much the simulated bones of a bone and below are drawn from their bodies rather than from the animation. The bodies simulate whatever the weight, 0 draws the animation and 1 the bodies (the default). Weights are kept.

```bp
UMeshletComponent.SetRagdollBlendWeight
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Bone of the pose source, None for every bone. |
| **Weight** | Float | Blend weight, clamped to [0, 1]. |
| **Include Self** | Boolean | True to include Bone itself. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void SetRagdollBlendWeight(FName Bone, float Weight, bool bIncludeSelf = true);
```
:::

### Get Ragdoll Blend Weight {#getragdollblendweight}

Blend weight of a bone (see SetRagdollBlendWeight), 1 if none was set or the bone is unknown.

```bp
UMeshletComponent.GetRagdollBlendWeight
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Float | 0 for the animation only, 1 for physics only. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

float GetRagdollBlendWeight(FName Bone);
```
:::

### Is Bone Simulated {#isbonesimulated}

Returns true if the body of Bone simulates.

```bp
UMeshletComponent.IsBoneSimulated
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if physics moves the bone. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsBoneSimulated(FName Bone);
```
:::

### Blend Out Ragdoll {#blendoutragdoll}

Ends the ragdoll, the mesh blending from where its bodies left it back to the animation. The bodies follow the drawn pose meanwhile. Moving the component during the blend, to where the ragdoll lies to get up there, keeps the start of the blend where it was.

```bp
UMeshletComponent.BlendOutRagdoll
```

| Input | Type | Description |
| --- | --- | --- |
| **Blend Time** | Float | Seconds of the blend, 0 ends the ragdoll at once. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if the mesh is not a ragdoll. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool BlendOutRagdoll(float BlendTime = 0.3f);
```
:::

### Is Ragdoll Blending {#isragdollblending}

Returns true while the mesh blends from a ragdoll back to its animation.

```bp
UMeshletComponent.IsRagdollBlending
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True while a blend back to the animation is running. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsRagdollBlending();
```
:::

### Is Ragdoll {#isragdoll}

Returns true while a body simulates, the whole mesh or a part of it.

```bp
UMeshletComponent.IsRagdoll
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if physics moves at least one body. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsRagdoll();
```
:::

### Get Constraint Names {#getconstraintnames}

Names of the ragdoll's joints (physics asset and those added at runtime).

```bp
UMeshletComponent.GetConstraintNames
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Array of Names | The names of all the joints. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

TArray<FName> GetConstraintNames();
```
:::

### Get Constraint Bones {#getconstraintbones}

Bones of the two bodies a joint holds.

```bp
UMeshletComponent.GetConstraintBones
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint. |

| Output | Type | Description |
| --- | --- | --- |
| **Child Bone** | Name | Receives the bone of Body1. |
| **Parent Bone** | Name | Receives the bone of Body2. |
| **Return Value** | Boolean | False if there is no such joint. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool GetConstraintBones(FName Joint, FName& ChildBone, FName& ParentBone);
```
:::

### Add Constraint {#addconstraint}

Adds a joint between the bodies of two bones, at the child's bone, the pose they have now being its rest. It holds them as a ball joint, an angle of 0 locks, 180 frees, anything between limits.

```bp
UMeshletComponent.AddConstraint
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the new joint, unique. |
| **Child Bone** | Name | Bone of the body held as Body1. |
| **Parent Bone** | Name | Bone of the body held as Body2. |
| **Swing 1** | Float | Swing 1 limit in degrees. |
| **Swing 2** | Float | Swing 2 limit in degrees. |
| **Twist** | Float | Twist limit in degrees. |
| **Disable Collision** | Boolean | True if the two bodies stop colliding with each other. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if a bone has no body or the name is taken. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool AddConstraint(
    FName Joint,
    FName ChildBone,
    FName ParentBone,
    float Swing1 = 45.f,
    float Swing2 = 45.f,
    float Twist = 45.f,
    bool bDisableCollision = true);
```
:::

### Remove Constraint {#removeconstraint}

Removes a joint for good (ResetConstraints brings back the physics asset's). Returns false if there is none.

```bp
UMeshletComponent.RemoveConstraint
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no joint of that name. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool RemoveConstraint(FName Joint);
```
:::

### Break Constraint {#breakconstraint}

Breaks a joint, its bodies part until RestoreConstraint. Returns false if there is none.

```bp
UMeshletComponent.BreakConstraint
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no joint of that name. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool BreakConstraint(FName Joint);
```
:::

### Restore Constraint {#restoreconstraint}

Makes a broken joint hold again, its bodies pulled back together.

```bp
UMeshletComponent.RestoreConstraint
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no such joint, or if a cut took one of its bodies. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool RestoreConstraint(FName Joint);
```
:::

### Is Constraint Broken {#isconstraintbroken}

Returns true if the joint is broken.

```bp
UMeshletComponent.IsConstraintBroken
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the joint exists and is broken. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsConstraintBroken(FName Joint);
```
:::

### Set Constraint Angular Limits {#setconstraintangularlimits}

Sets a joint's angular limits. An Angle of 0 locks, 180 frees, anything between limits.

```bp
UMeshletComponent.SetConstraintAngularLimits
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |
| **Swing 1** | Float | Limit on the first swing axis, in degrees. |
| **Swing 2** | Float | Limit on the second swing axis, in degrees. |
| **Twist** | Float | Limit of the twist, in degrees. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no such joint. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetConstraintAngularLimits(FName Joint, float Swing1, float Swing2, float Twist);
```
:::

### Get Constraint Angular Limits {#getconstraintangularlimits}

A joint's angular limits in degrees, 0 when locked, 180 when free.

```bp
UMeshletComponent.GetConstraintAngularLimits
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |

| Output | Type | Description |
| --- | --- | --- |
| **Swing 1** | Float | Limit on the first swing axis, in degrees. |
| **Swing 2** | Float | Limit on the second swing axis, in degrees. |
| **Twist** | Float | Limit of the twist, in degrees. |
| **Return Value** | Boolean | False if there is no such joint. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool GetConstraintAngularLimits(FName Joint, float& Swing1, float& Swing2, float& Twist);
```
:::

### Set Constraint Linear Limit {#setconstraintlinearlimit}

Sets how far a joint lets its bodies part, on all three axes.

```bp
UMeshletComponent.SetConstraintLinearLimit
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |
| **Limit** | Float | 0 holds them together, a positive distance limits (cm), a negative one frees them. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no such joint. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetConstraintLinearLimit(FName Joint, float Limit);
```
:::

### Set Constraint Breakable {#setconstraintbreakable}

Makes a joint breaks past a force, as the physics asset's thresholds do.

```bp
UMeshletComponent.SetConstraintBreakable
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |
| **Linear Threshold** | Float | Force pulling the bodies apart, 0 for never. |
| **Angular Threshold** | Float | Torque twisting them, 0 for never. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no such joint. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetConstraintBreakable(FName Joint, float LinearThreshold, float AngularThreshold);
```
:::

### Set Constraint Collision {#setconstraintcollision}

Lets the two bodies of a joint collide with each other or not. Returns false if there is no such joint.

```bp
UMeshletComponent.SetConstraintCollision
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |
| **Collide** | Boolean | True to let the two bodies of the joint collide with each other. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no joint of that name. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetConstraintCollision(FName Joint, bool bCollide);
```
:::

### Set Constraint Angular Drive {#setconstraintangulardrive}

Drives a joint toward an orientation, the child's frame relative to the parent's (a muscle, or a motor).

```bp
UMeshletComponent.SetConstraintAngularDrive
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, from Get Constraint Names. |
| **Target** | Rotator | Orientation the drive pulls toward. |
| **Stiffness** | Float | Strength of the pull, 0 turns the drive off. |
| **Damping** | Float | Resistance to the joint's spin. |
| **Max Force** | Float | Most torque the drive gives, 0 for no limit. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if there is no such joint. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetConstraintAngularDrive(
    FName Joint,
    FRotator Target,
    float Stiffness,
    float Damping,
    float MaxForce = 0.f);
```
:::

### Set Constraint Profile {#setconstraintprofile}

Applies a named constraint profile of the physics asset (None for its default settings).

```bp
UMeshletComponent.SetConstraintProfile
```

| Input | Type | Description |
| --- | --- | --- |
| **Joint** | Name | Name of the joint, None for every joint of the physics asset. |
| **Profile** | Name | Profile name, as authored in the physics asset editor. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | False if no joint of the physics asset has that name. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetConstraintProfile(FName Joint, FName Profile);
```
:::

### Reset Constraints {#resetconstraints}

Makes the joints again from the physics asset, added joints go, removed and broken ones come back.

```bp
UMeshletComponent.ResetConstraints
```

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void ResetConstraints();
```
:::

## Geometry {#umeshletcomponent-geometry}

### Set Vertex Position {#setvertexposition}

Moves a vertex. On a skinned mesh this is its rest position.

```bp
UMeshletComponent.SetVertexPosition
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique identifier of the target vertex. |
| **New Position** | Vector | The new position, given in Space. |
| **Space** | [Meshlet Space](./types#emeshletspace) | The space positions are given in: World (the level's) or Local (the component's own). |

> Call CommitGeometry() once a batch of vertex edits is finished to update the GPU buffers.

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void SetVertexPosition(
    int32 VertexID,
    FVector NewPosition,
    EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Add Vertex {#addvertex}

Adds a new vertex to the dynamic mesh.

```bp
UMeshletComponent.AddVertex
```

| Input | Type | Description |
| --- | --- | --- |
| **Position** | Vector | Position of the new vertex, given in Space. |
| **Normal** | Vector | Surface normal vector. |
| **UV** | Vector 2D | Texture coordinates (channel 0) |
| **Space** | [Meshlet Space](./types#emeshletspace) | The space positions are given in: World (the level's) or Local (the component's own). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The unique Vertex ID assigned to the new vertex. |

> Call CommitGeometry() after adding all vertices and triangles to upload the to the GPU.

::: details C++
```cpp
#include "Components/MeshletComponent.h"

int32 AddVertex(
    FVector Position,
    FVector Normal,
    FVector2D UV,
    EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Add Triangle {#addtriangle}

Adds a new triangle referencing three existing vertices.

```bp
UMeshletComponent.AddTriangle
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex A** | Integer | First vertex ID. |
| **Vertex B** | Integer | Second vertex ID. |
| **Vertex C** | Integer | Third vertex ID. |

| Output | Type | Description |
| --- | --- | --- |
| **New Triangle** | Integer | Output parameter receiving the newly created triangle ID. |
| **Return Value** | Boolean | True if triangle was successfully added, false if vertex indices were invalid or degenerate. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool AddTriangle(int32 VertexA, int32 VertexB, int32 VertexC, int32& NewTriangle);
```
:::

### Remove Triangle {#removetriangle}

Remove a specific triangle by its ID.

```bp
UMeshletComponent.RemoveTriangle
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | Unique ID of the triangle to delete (base or edited triangle). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the triangle existed and was deleted, false otherwise. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool RemoveTriangle(int32 TriangleID);
```
:::

### Remove Vertex {#removevertex}

Removes a vertex and automatically deletes all triangles referencing it.

```bp
UMeshletComponent.RemoveVertex
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique ID of the vertex to remove. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the vertex was found and removed. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool RemoveVertex(int32 VertexID);
```
:::

### Commit Geometry {#commitgeometry}

Shows the pending edits (vertices, triangles, weights). Nothing changes on screen before this call.

```bp
UMeshletComponent.CommitGeometry
```

| Input | Type | Description |
| --- | --- | --- |
| **Collision** | Boolean | True to rebuild the collision too. Leave it off while a shape is still changing, and turn it on for the last commit. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void CommitGeometry(bool bCollision = true);
```
:::

### Reset Geometry {#resetgeometry}

Discards all runtime modifications and restores the component to its original baked asset geometry.

```bp
UMeshletComponent.ResetGeometry
```

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void ResetGeometry();
```
:::

### Get Vertex Position {#getvertexposition}

The position of a vertex as it is drawn. On a skinned mesh it includes the pose.

```bp
UMeshletComponent.GetVertexPosition
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique ID of the vertex. |
| **Space** | [Meshlet Space](./types#emeshletspace) | The space positions are given in: World (the level's) or Local (the component's own). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Vector | The position of the vertex as drawn. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

FVector GetVertexPosition(int32 VertexID, EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Rest Position {#restposition}

The position of a vertex before the pose. The same as Get Vertex Position on a mesh that is not skinned.

```bp
UMeshletComponent.RestPosition
```

| Input | Type | Description |
| --- | --- | --- |
| **Vertex ID** | Integer | Unique ID of the vertex. |
| **Space** | [Meshlet Space](./types#emeshletspace) | The space positions are given in: World (the level's) or Local (the component's own). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Vector | The position of the vertex before the animation. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

FVector RestPosition(int32 VertexID, EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Get Triangle Vertices {#gettrianglevertices}

Retrieves the vertex IDs forming a specific triangle.

```bp
UMeshletComponent.GetTriangleVertices
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | Unique identifier of the triangle. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Int Vector | Vector of 3 vertex IDs (X, Y, Z). Values will be negative if the triangle does not exist. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

FIntVector GetTriangleVertices(int32 TriangleID);
```
:::

### Get Triangle Positions {#gettrianglepositions}

Reads the three corners of a triangle as they are drawn.

```bp
UMeshletComponent.GetTrianglePositions
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | Unique identifier of the target triangle. |
| **Space** | [Meshlet Space](./types#emeshletspace) | The space positions are given in: World (the level's) or Local (the component's own). |

| Output | Type | Description |
| --- | --- | --- |
| **A** | Vector | Output position of the first vertex. |
| **B** | Vector | Output position of the second vertex. |
| **C** | Vector | Output position of the third vertex. |
| **Return Value** | Boolean | True if the triangle exists and positions were populated, false otherwise. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool GetTrianglePositions(
    int32 TriangleID,
    FVector& A,
    FVector& B,
    FVector& C,
    EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Is Triangle Valid {#istrianglevalid}

Checks whether a triangle ID refers to an active, living triangle.

```bp
UMeshletComponent.IsTriangleValid
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | Unique identifier of the triangle to test. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the triangle is currently valid. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsTriangleValid(int32 TriangleID);
```
:::

### Create Triangle Array {#createtrianglearray}

Allocates and returns a new UMeshletTriangleArray tracking this component. Used for spatial selections, queries, and bulk editing.

```bp
UMeshletComponent.CreateTriangleArray
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Triangle Array](./triangle-array) | The new array, empty. Keep it in a variable for as long as you need it. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

UMeshletTriangleArray* CreateTriangleArray();
```
:::

### Count Mesh Component {#countmeshcomponent}

The number of separate parts the mesh is made of: 1 when it holds together.

```bp
UMeshletComponent.CountMeshComponent
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The number of separate parts. 1 means that the mesh holds together. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

int32 CountMeshComponent();
```
:::

### Get Cut Face {#getcutface}

The largest face the cuts made on this piece, as drawn, in world space: its centre, its normal out of the piece, its area in square centimetres. On a piece just separated, the face it was cut off by.

```bp
UMeshletComponent.GetCutFace
```

| Output | Type | Description |
| --- | --- | --- |
| **Location** | Vector | Center of the face, in world space. |
| **Normal** | Vector | Direction of the face, out of the mesh. |
| **Area** | Float | Area of the face, in square centimeters. |
| **Return Value** | Boolean | False when the piece has no cut face. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool GetCutFace(FVector& Location, FVector& Normal, float& Area);
```
:::

### Find Nearest Vertex {#findnearestvertex}

Returns the corner of a triangle closest to a position, as drawn (posed on a skinned mesh).

```bp
UMeshletComponent.FindNearestVertex
```

| Input | Type | Description |
| --- | --- | --- |
| **Triangle ID** | Integer | Unique identifier of the triangle. |
| **Position** | Vector | The position to compare the corners with. |
| **Space** | [Meshlet Space](./types#emeshletspace) | the space Position is given in. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Integer | The vertex ID of the closest corner, -1 if the triangle does not exist. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

int32 FindNearestVertex(
    int32 TriangleID,
    FVector Position,
    EMeshletSpace Space = EMeshletSpace::World);
```
:::

## Queries {#umeshletcomponent-queries}

### Raycast {#raycast}

Fast raycast against the component's meshlets using the hierarchical BVH acceleration structure.

```bp
UMeshletComponent.Raycast
```

| Input | Type | Description |
| --- | --- | --- |
| **Origin** | Vector | Ray start position in world space. |
| **Direction** | Vector | Normalized ray direction vector. |
| **Max Dist** | Float | Maximum ray travel distance in centimeters. |

| Output | Type | Description |
| --- | --- | --- |
| **Out Hit** | [Meshlet Hit Result](./trace#fmeshlethitresult) | Hit result containing world position, normal, distance, meshlet index, and triangle ID. |
| **Return Value** | Boolean | True if an intersection occurred. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool Raycast(FVector Origin, FVector Direction, float MaxDist, FMeshletHitResult& OutHit);
```
:::

### Overlap Sphere {#overlapsphere}

Collects all triangles overlapping a spherical volume in world space.

```bp
UMeshletComponent.OverlapSphere
```

| Input | Type | Description |
| --- | --- | --- |
| **Center** | Vector | Center of the sphere in world coordinates. |
| **Radius** | Float | Radius of the sphere in centimeters. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Triangle Array](./triangle-array) | A new UMeshletTriangleArray containing references to all overlapping triangles. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

UMeshletTriangleArray* OverlapSphere(FVector Center, float Radius);
```
:::

### Overlap Box {#overlapbox}

Collects all triangles overlapping an oriented bounding box in world space.

```bp
UMeshletComponent.OverlapBox
```

| Input | Type | Description |
| --- | --- | --- |
| **Center** | Vector | Center of the box in world coordinates. |
| **Half Extent** | Vector | Box half-extents along the local axes (X, Y, Z). |
| **Rotation** | Rotator | Orientation of the bounding box. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Triangle Array](./triangle-array) | A new UMeshletTriangleArray containing references to all overlapping triangles. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

UMeshletTriangleArray* OverlapBox(FVector Center, FVector HalfExtent, FRotator Rotation);
```
:::

### Overlap Cylinder {#overlapcylinder}

Collects all triangles overlapping an oriented cylinder in world space.

```bp
UMeshletComponent.OverlapCylinder
```

| Input | Type | Description |
| --- | --- | --- |
| **Center** | Vector | Center of the cylinder in world coordinates. |
| **Radius** | Float | Cylinder radius in centimeters. |
| **Half Height** | Float | Cylinder half-height along its central axis. |
| **Rotation** | Rotator | Orientation of the cylinder. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Triangle Array](./triangle-array) | A new UMeshletTriangleArray containing references to all overlapping triangles. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

UMeshletTriangleArray* OverlapCylinder(
    FVector Center,
    float Radius,
    float HalfHeight,
    FRotator Rotation);
```
:::

## Bones {#umeshletcomponent-bones}

### Add Bone {#addbone}

Adds a new runtime procedural bone attached to a parent bone.

```bp
UMeshletComponent.AddBone
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name for the new bone (must be unique). |
| **Parent** | Name | Name of the parent bone in the hierarchy. |
| **Rest** | Transform | Rest transform of the new bone, given in Space. |
| **Space** | [Meshlet Space](./types#emeshletspace) | The space positions are given in: World (the level's) or Local (the component's own). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone was added, false if the name is already taken or the parent is unknown (maximum 256 bones). |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool AddBone(FName Bone, FName Parent, FTransform Rest, EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Remove Bone {#removebone}

Removes a procedural bone. Vertices previously influenced by this bone fall back to following its parent.

```bp
UMeshletComponent.RemoveBone
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone to remove. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone was found and removed. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool RemoveBone(FName Bone);
```
:::

### Restore Bone {#restorebone}

Restores a previously removed procedural bone.

```bp
UMeshletComponent.RestoreBone
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone to restore. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone was restored. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool RestoreBone(FName Bone);
```
:::

### Set Bone Editable {#setboneeditable}

Takes a bone of the asset as a bone added at runtime. It keeps its vertices, sockets and collision, and starts where it is drawn now. The bones below keep their animation relative to it and follow it.

```bp
UMeshletComponent.SetBoneEditable
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of a bone of the asset. |
| **Editable** | Boolean | False gives the bone back to the animation. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone is a bone of the asset. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetBoneEditable(FName Bone, bool bEditable = true);
```
:::

### Is Bone Editable {#isboneeditable}

True if a bone of the asset was made editable or added at runtime.

```bp
UMeshletComponent.IsBoneEditable
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if you move the bone yourself: it was added in game, or taken from the animation. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsBoneEditable(FName Bone);
```
:::

### Set Bone Local Transform {#setbonelocaltransform}

Updates the local transform of a procedural bone relative to its parent.

```bp
UMeshletComponent.SetBoneLocalTransform
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the target procedural bone. |
| **Local** | Transform | New local transform relative to the parent bone. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the transform was updated. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetBoneLocalTransform(FName Bone, FTransform Local);
```
:::

### Set Bone Transform {#setbonetransform}

Places a bone added at runtime where Transform says. Its local transform under the parent is worked out from the parent's current pose, and the bone then keeps it as the parent moves.

```bp
UMeshletComponent.SetBoneTransform
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of a bone added by AddBone (a bone of the asset or of the engine skeleton is refused). |
| **Transform** | Transform | Where the bone stands. |
| **Space** | [Meshlet Space](./types#emeshletspace) | The space Transform is given in. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone was placed. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SetBoneTransform(FName Bone, FTransform Transform, EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Get Bone Local Transform {#getbonelocaltransform}

Retrieves the current local transform of a procedural bone relative to its parent.

```bp
UMeshletComponent.GetBoneLocalTransform
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the target bone. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Transform | The transform of the bone under its parent. Identity if the bone is not editable. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

FTransform GetBoneLocalTransform(FName Bone);
```
:::

### Get Skin Bone Transform {#getskinbonetransform}

The current transform of a skin bone.

```bp
UMeshletComponent.GetSkinBoneTransform
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the target bone. |
| **Space** | [Meshlet Space](./types#emeshletspace) | The space positions are given in: World (the level's) or Local (the component's own). |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Transform | The transform of the bone as drawn. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

FTransform GetSkinBoneTransform(FName Bone, EMeshletSpace Space = EMeshletSpace::World);
```
:::

### Add Bone Collision {#addbonecollision}

Gives a skin bone its own body, following the bone as it moves. The body is fitted to the vertices whose strongest weight is this bone. That part leaves the collision it belonged to. Hits on body report the bone in Hit.BoneName .

```bp
UMeshletComponent.AddBoneCollision
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of a skin bone |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the body was made. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool AddBoneCollision(FName Bone);
```
:::

### Remove Bone Collision {#removebonecollision}

Removes a bone's collision body. Its part no longer collides (AddBoneCollision gives it one again). RemoveBone, ResetGeometry and a separation taking the part away do it on their own.

```bp
UMeshletComponent.RemoveBoneCollision
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | FName of the bone. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if a body was removed. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool RemoveBoneCollision(FName Bone);
```
:::

### Has Bone Collision {#hasbonecollision}

Returns true if the bone has its own collision body (AddBoneCollision).

```bp
UMeshletComponent.HasBoneCollision
```

| Input | Type | Description |
| --- | --- | --- |
| **Bone** | Name | Name of the bone. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if the bone has a body of its own. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool HasBoneCollision(FName Bone);
```
:::

## Save {#umeshletcomponent-save}

### Save Edits {#saveedits}

Writes this component's edits for a save game. Save its geometry, weights and collision, compressed. Vertex and triangle IDs are renumbered as a separated piece's are, the same way on every load.

```bp
UMeshletComponent.SaveEdits
```

| Output | Type | Description |
| --- | --- | --- |
| **Out Data** | Array of Bytes | The saved edits. |
| **Return Value** | Boolean | True if written (false: no asset) |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool SaveEdits(TArray<uint8>& OutData);
```
:::

### Load Edits {#loadedits}

Restores edits SaveEdits wrote, over the intact asset. Refused when written for another asset or another version of the save format, for a piece (pieces come back with LoadActorEdits, which makes them again).

```bp
UMeshletComponent.LoadEdits
```

| Input | Type | Description |
| --- | --- | --- |
| **Data** | Array of Bytes | What SaveEdits wrote. |

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if restored. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool LoadEdits(const TArray<uint8>& Data);
```
:::

### Save Actor Edits {#saveactoredits}

Writes the edits of every meshlet component of an actor for a save game, the pieces separations cut from them included.

```bp
UMeshletComponent.SaveActorEdits
```

| Input | Type | Description |
| --- | --- | --- |
| **Actor** | Actor | The actor. |

| Output | Type | Description |
| --- | --- | --- |
| **Out Data** | Array of Bytes | The saved edits. |
| **Return Value** | Boolean | True if written. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

static bool SaveActorEdits(AActor* Actor, TArray<uint8>& OutData);
```
:::

### Load Actor Edits {#loadactoredits}

Restores what SaveActorEdits wrote: each component by its name, the pieces made again where they were and moving as they were. The pieces the actor has now go first.

```bp
UMeshletComponent.LoadActorEdits
```

| Input | Type | Description |
| --- | --- | --- |
| **Actor** | Actor | The actor, with the components it had when saved. |
| **Data** | Array of Bytes | What SaveActorEdits wrote. |

| Output | Type | Description |
| --- | --- | --- |
| **Out Pieces** | [Array of Meshlet Dynamic Mesh Components](./meshlet-component#umeshletcomponent) | The pieces made again. |
| **Return Value** | Boolean | True if every component and pieces was restored. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

static bool LoadActorEdits(
    AActor* Actor,
    const TArray<uint8>& Data,
    TArray<UMeshletComponent*>& OutPieces);
```
:::

### Is Piece {#ispiece}

True for a piece a separation made, false for a component placed by hand.

```bp
UMeshletComponent.IsPiece
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | Boolean | True if a separation created this component. |

::: details C++
```cpp
#include "Components/MeshletComponent.h"

bool IsPiece();
```
:::

## Collision {#umeshletcomponent-collision}

### Rebuild Collision {#rebuildcollision}

Triggers an immediate reconstruction of the Chaos physics collision convex hulls.

```bp
UMeshletComponent.RebuildCollision
```

::: details C++
```cpp
#include "Components/MeshletComponent.h"

void RebuildCollision();
```
:::

## Meshlet Actor {#ameshletactor}

An actor holding one meshlet component, placed in a level like a static mesh actor. Dragging a Meshlet Data Asset from the Content Drawer into a viewport makes one.

C++: `AMeshletActor`

### Get Meshlet Component {#getmeshletcomponent}

The meshlet component, root of the actor.

```bp
AMeshletActor.GetMeshletComponent
```

| Output | Type | Description |
| --- | --- | --- |
| **Return Value** | [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | The component that draws the mesh, root of the actor. |

::: details C++
```cpp
#include "Components/MeshletActor.h"

UMeshletComponent* GetMeshletComponent();
```
:::
