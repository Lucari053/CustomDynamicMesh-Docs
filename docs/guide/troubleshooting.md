# Troubleshooting

## The mesh is not cut

- **Blade:** is the component in its targets, and **Cutting** on? The blade cuts nothing it was not given. Turn on **Log** to see what it does.
- **Slice by Rectangle:** the rectangle must cover the whole section. Make it larger.
- **Boolean on a character:** the operation is refused where the mesh crosses itself in this pose.
- Check that the slot is not in **Locked Slots**.

## I see through the cut

The mesh has holes, so it is cut as a surface. Open the asset and click [Make Cut Ready](./assets#make-cut-ready).

## The mesh is cut but holds together

Nothing separated it. A blade without **Slice Through** and a boolean never separate. See [Separating Pieces](./separation).

If you did separate, some matter still joins the parts. **Count Mesh Component** gives the number of parts: 1 means that it holds together. Bones or beams inside may be what holds it.

## A thin lip stays where the cut starts

The target was added when the blade was already inside. Add it in the blade's own **Begin Overlap**. See [Blade](./blade#set-it-up).

## The mesh is grey

A skinned mesh needs materials with **Used with Skeletal Mesh**. See [Materials](./materials#skinned-meshes).

## The character does not move

- With **Anim Class**: the animation Blueprint must use the skeleton of the source mesh.
- With **Set Pose Source**: a hidden source may stop animating. Set its **Visibility Based Anim Tick Option** to **Always Tick Pose and Refresh Bones**.

## Bones fall out of the body

Fill [Nested Slots](./nested-matter) so that inner parts stay with the matter around them.

## Pieces do not trigger my overlaps

A piece takes **Generate Overlap Events** from the mesh it left. Turn it on there. See [Separating Pieces](./separation#what-a-piece-keeps).

## The trace gives no triangle

On a skinned mesh, turn on **Trace Complex**. Without it, the trace meets the physics asset. The engine's own traces never give a triangle. See [Which trace to use](./queries#which-trace).

## My edit changes the wrong place

You kept a triangle or vertex ID, and the mesh was edited since. Keep a [triangle array](./editing#why-not-keep-triangle-ids) instead.

## A vertex jumps when I set its position

On a skinned mesh, read **Rest Position**, not **Get Vertex Position**. See [Rest and drawn positions](./editing#single-vertices).
