# Blueprint Reference

Every node, property and event of the plugin, as the Blueprint editor shows them. The C++ declaration is folded under each one.

To use the plugin from C++, add `"CustomDynamicMesh"` to the dependencies of your module's `Build.cs`.

## Meshlet Component

| Type | Description |
| --- | --- |
| [Meshlet Dynamic Mesh Component](./meshlet-component#umeshletcomponent) | Draws a meshlet asset and holds the edits of this instance: cuts, booleans, vertices, bones, collision. |
| [Meshlet Actor](./meshlet-component#ameshletactor) | An actor holding one meshlet component, placed in a level like a static mesh actor. |

## Triangle Array

| Type | Description |
| --- | --- |
| [Meshlet Triangle Array](./triangle-array) | A selection of triangles of one meshlet component. |

## Blade Component

| Type | Description |
| --- | --- |
| [Meshlet Blade Component](./blade#umeshletbladecomponent) | A blade that cuts the meshlet components it is given, along the volume it sweeps as it moves. |
| [Meshlet Cut Hit](./blade#fmeshletcuthit) | Where and what a blade step cut. |
| [Meshlet Blade Kind](./blade#emeshletbladekind) | The shape of a blade. |

## Booleans, Slices and Separation

| Type | Description |
| --- | --- |
| [Meshlet Boolean Library](./boolean-slice#umeshletbooleanlibrary) | Takes a shape out of a mesh, adds it, or keeps only what lies inside it. |
| [Meshlet Slice Library](./boolean-slice#umeshletslicelibrary) | Instant cuts along a plane or a rectangle, which remove no matter. |
| [Meshlet Separate Async](./boolean-slice#umeshletseparateasync) | Blueprint node that turns the disconnected parts of a mesh into separate components, without blocking the game. |
| [Meshlet Bool Op](./boolean-slice#emeshletboolop) | What a boolean does with its shape. |

## Line Trace

| Type | Description |
| --- | --- |
| [Meshlet Trace Library](./trace#umeshlettracelibrary) | Line traces that hit meshlet components on their drawn triangles, where the traces of the engine hit their collision. |
| [Meshlet Hit Result](./trace#fmeshlethitresult) | Hit result structure returned by meshlet spatial raycasts and geometric queries. |

## Import and Export

| Type | Description |
| --- | --- |
| [Meshlet File Library](./files#umeshletfilelibrary) | Meshes to files and back, at runtime and in the editor, with no engine importer: OBJ and FBX written and read by the plugin. |
| [Meshlet Import Async](./files#umeshletimportasync) | An OBJ or FBX read and baked on the workers, the game never waiting on it: only the asset object is made on the game thread. |
| [Meshlet File Axes](./files#emeshletfileaxes) | How a file's axes stand against Unreal's (Z up, left handed, centimeters). |

## Crowd

| Type | Description |
| --- | --- |
| [Meshlet Crowd Subsystem](./crowd#umeshletcrowdsubsystem) | Ranks the meshlet components that joined the crowd (bJoinCrowd) and gives each one its band. |
| [Meshlet Crowd Config](./crowd#fmeshletcrowdconfig) | How a world ranks its crowd and what each band costs. |
| [Meshlet Crowd Band](./crowd#fmeshletcrowdband) | One band of a crowd. |
| [Meshlet Crowd Bodies](./crowd#emeshletcrowdbodies) | What the bone bodies of a crowd member do in a band. |

## Data Asset and Conversion

| Type | Description |
| --- | --- |
| [Meshlet Data Asset](./data-asset#umeshletdataasset) | The baked mesh a meshlet component draws: its meshlets, LOD levels, materials, collision hulls and, for a skinned mesh, its bones. |
| [Converter Utility](./data-asset#uconverterutility) | Blueprint function library providing asset baking utilities. |
| [Meshlet Repair Settings](./data-asset#fmeshletrepairsettings) | Settings of a Make Cut Ready, kept on the asset so a new conversion is repaired the same way. |
| [Meshlet Repair Merge](./data-asset#emeshletrepairmerge) | Which separate shells crossing each other Make Cut Ready merges into one. |

## Shared Types

| Type | Description |
| --- | --- |
| [Meshlet Space](./types#emeshletspace) | Where a position or transform given to or returned by the component. |
| [Meshlet Select](./types#emeshletselect) | Boolean set operation mode applied during spatial triangle selection. |
| [Meshlet Bone Weight](./types#fmeshletboneweight) | Represents a bone influence weight targeting a specific named skeletal bone. |
| [Meshlet Nested Slot](./types#fmeshletnestedslot) | A material slot whose matter lies inside another's, its pieces stay with the matter around them. |
