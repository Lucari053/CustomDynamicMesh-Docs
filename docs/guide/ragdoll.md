# Ragdoll

A skinned component with a physics asset can become a ragdoll. This needs **Bodies on Bones**, which is on by default.

## The whole mesh

```bp
on = UMeshletComponent.SetRagdoll Enable=true
```

The ragdoll starts with the speed the animation gave. To go back to the animation, blend over a time in seconds:

```bp
off = UMeshletComponent.BlendOutRagdoll
```

**Set Ragdoll** with **Enable** off goes back at once. If the mesh has moved away from its actor, move the component to it during the blend. The start of the blend stays in place.

::: details C++
```cpp
Mesh->SetRagdoll(true);
Mesh->BlendOutRagdoll(0.5f);
```
:::

## A part of the mesh

**Set Ragdoll Below** simulates a bone and those under it, while the rest keeps its animation.

```bp
UMeshletComponent.SetRagdollBelow Simulate=true
```

**Set Ragdoll Blend Weight** mixes physics and animation, from `0` for the animation only to `1` for physics only.

## Joints

The joints come from the physics asset. You can change them in game:

| Node | Effect |
| --- | --- |
| **Break Constraint**, **Restore Constraint** | Breaks a joint, or makes it hold again |
| **Set Constraint Breakable** | Breaks it past a force |
| **Set Constraint Angular Limits**, **Set Constraint Linear Limit** | Changes how far it moves |
| **Set Constraint Angular Drive** | Pulls it toward an angle |
| **Add Constraint**, **Remove Constraint** | Adds or removes one |
| **Reset Constraints** | Back to the physics asset |

**On Constraint Broken** is called when a joint breaks, by force or because a cut took one of its bodies.

## After a cut

Detached parts fall as ragdolls when they keep bones. A part with a single body falls as a rigid object.
