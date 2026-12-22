# Console Variables

| Variable | Default | Effect |
| --- | --- | --- |
| `r.Meshlet.LodPixels` | `1` | Error a coarser level of detail may show, in pixels. Higher draws fewer triangles. `0` always draws the finest level. |
| `r.Meshlet.LodEditPixels` | `32` | On an edited instance, a group of triangles smaller than this on screen may be drawn as if it were intact. `0` turns this off. |
| `r.RayTracing.Geometry.Meshlets` | `1` | Draws meshlet components in ray tracing effects. |
| `meshlet.Visualize` | `0` | Colors every meshlet component, see below. |

## meshlet.Visualize

| Value | View | Colors |
| --- | --- | --- |
| `0` | Off | |
| `1` | Meshlets | One color per meshlet |
| `2` | Triangles | One color per triangle |
| `3` | Edition | Grey: intact. Yellow: private copy. Orange: made by an edit. Red: moved vertex. |
| `4` | Material slot | One color per slot |
| `5` | Skin | The colors of the bones, mixed by weight. Grey: no weight. |
| `6` | Draw sharing | Green: drawn with other instances. Red: drawn on its own. |
