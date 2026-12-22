# Animation

Convert a skeletal mesh to get a skinned asset. A component that uses it plays animations, and keeps its edits while it moves.

## Two ways to animate it

### On its own

Set **Anim Class** to an animation Blueprint made for the same skeleton. The component plays it with a hidden, light mesh. **Get Pose Component** gives access to it, to play a montage for example.

```bp
UMeshletComponent.GetPoseComponent
```

### From another mesh

Call **Set Pose Source** with a skeletal mesh component. Bones are matched by name. Hide the original mesh so that only the meshlet one shows.

```bp
begin = event Event BeginPlay @1,1
mesh = get @1,2 -> Meshlet:object
body = get @2,2 -> Skeletal Mesh:object
src = UMeshletComponent.SetPoseSource @2,1
hide = call Set Visibility @3,1 (Target:object, New Visibility:bool=false)
begin > src > hide
mesh.Meshlet > src.Target
body.Skeletal Mesh > src.Source
body.Skeletal Mesh > hide.Target
```

Then set **Visibility Based Anim Tick Option** of the hidden mesh to **Always Tick Pose and Refresh Bones**. Otherwise it may stop animating.

::: details C++
```cpp
MeshletBody->SetPoseSource(GetMesh());
GetMesh()->SetVisibility(false);
GetMesh()->VisibilityBasedAnimTickOption = EVisibilityBasedAnimTickOption::AlwaysTickPoseAndRefreshBones;
```
:::

## Root motion

With **Anim Class**, set **Root Motion Mode** in the animation Blueprint, and keep **Apply Root Motion** on. A character passes the motion to its movement component. Any other actor is moved directly.

## Sockets

The sockets of the source mesh are available, and every bone works as a socket. Sockets are edited on the source mesh: change them there, then click **Rebuild** on the meshlet asset.

## Edit and cut

Every tool works on an animated mesh, in the pose on screen. After a separation:

- The part that stays keeps its animation.
- A detached part with bodies in the physics asset falls as a ragdoll.
- **Is Bone Cut** tells whether a bone has left the mesh.
