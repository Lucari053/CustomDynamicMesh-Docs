# Nested Matter

A body can hold bones, a wall can hold beams. Each inner part is a closed shell of its own, inside another, in its own material slot. Without help, a cut would let every shell fall apart on its own.

## Keep the inside with the outside

Tell the plugin which slot lies inside which, with **Nested Slots**:

| Inner | Outer |
| --- | --- |
| `Bone` | `Flesh` |
| `Organs` | `Flesh` |

Set the list on the asset to use it everywhere, or on a component to replace the asset's list. After a cut, each piece of bone stays with the flesh around it.

## Make Cavities

When flesh is modelled as a full solid, its cut face covers the bone. The asset needs a cavity around each inner shell.

1. Fill **Nested Slots** on the asset.
2. Click **Make Cavities** in its details.

**Cavity Gap Mm** is the room left around each inner shell, in millimetres. You can click the button again after changing it: the new cavities replace the old ones.

## Lock a slot

A locked slot is never cut. Add it to **Locked Slots**, or call **Set Slot Locked** in game. For example, keep a skeleton whole while the flesh around it is cut away.
