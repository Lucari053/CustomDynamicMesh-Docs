# Choosing a Tool

| Tool | Use it when | Result |
| --- | --- | --- |
| [Incremental cut](./blade) | The cut follows a movement, frame after frame | A groove as wide as the blade, along its exact path |
| [Boolean](./booleans) | You take out or add a volume | The shape removed from the mesh, or joined to it |
| [Instant slice](./slices) | The whole cut happens at once, on a plane | Two sides, no matter removed |

All three work on static and skinned meshes. A skinned mesh is cut in the pose it is drawn in, and the result then follows the animation.

## Cost

- The incremental cut spreads its work. Each frame only pays for the matter the blade crossed since the last one.
- A boolean costs more when its shape has more faces. A sphere with a small **Tolerance** has many.
- A slice only looks at the triangles on its plane.

## Separation is a step of its own

Cutting changes the mesh. It does not split the component. Separation finds the parts that no longer hold together, and turns them into components.

| Tool | Who separates |
| --- | --- |
| Incremental cut | You, on the **On Cut Finished** event |
| Blade with **Slice Through** | The blade, when **Slice Separates** is on |
| Boolean | You, when you want it |
| Slice | The slice, when **Separate** is on |

See [Separating Pieces](./separation).
