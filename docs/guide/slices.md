# Instant Slice

A slice cuts in one call, along a plane. It removes no matter: both sides fit together exactly.

## By plane

**Slice by Plane** cuts along an infinite plane. Everything the plane crosses is cut.

```bp
UMeshletSliceLibrary.SliceByPlane Normal=0, 0, 1
```

::: details C++
```cpp
UMeshletSliceLibrary::SliceByPlane(Mesh, Point, Normal);
```
:::

## By rectangle

**Slice by Rectangle** limits the cut. It only cuts the sections that lie wholly inside the rectangle. A section that is only partly covered is left alone.

```bp
UMeshletSliceLibrary.SliceByRectangle Half Size=30, 30
```

::: details C++
```cpp
UMeshletSliceLibrary::SliceByRectangle(Mesh, Center, Rotation, FVector2D(30.f, 30.f));
```
:::

## Options

| Pin | Effect |
| --- | --- |
| **Separate** | Turns the detached parts into their own components. |
| **Impulse** | Upward speed given to them, in cm/s. |
| **Async** | Works on background threads. The result shows a few frames later. Turn it off only when you need the result at once. |

To be told when the pieces are ready, bind **On Pieces Separated** on the component before the call.

```bp
UMeshletComponent.OnPiecesSeparated
```
