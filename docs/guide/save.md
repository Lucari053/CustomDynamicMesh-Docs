# Save and Load

Edits can be written to an array of bytes, and stored in your save game.

| Function | Saves |
| --- | --- |
| **Save Edits**, **Load Edits** | One component |
| **Save Actor Edits**, **Load Actor Edits** | Every meshlet component of an actor, with the pieces cut from them |

```bp
save = UMeshletComponent.SaveActorEdits
set = call SET (Edits:byte[]) -> Edits:byte[]
save > set
save.Out Data > set.Edits
```

```bp
load = UMeshletComponent.LoadActorEdits
```

::: details C++
```cpp
// Save
TArray<uint8> Bytes;
UMeshletComponent::SaveActorEdits(Actor, Bytes);
SaveGame->Edits.Add(Actor->GetFName(), Bytes);

// Load, on an actor with the same components
TArray<UMeshletComponent*> Pieces;
UMeshletComponent::LoadActorEdits(Actor, Bytes, Pieces);
```
:::

The data holds the geometry, weights, added bones and collision. For an actor, it also holds where the pieces are and how fast they move.

## Good to know

- The asset itself is not in the data. Loading needs the same asset, unchanged since the save. A save is refused when the number of vertices or triangles of its asset has changed. A finer change is not detected, so do not edit an asset that your players have saves for.
- An asset imported in game disappears when the game closes, so edits made on it cannot be loaded in another session.
- Vertex and triangle IDs change on a load. Do not store them in your save game.
- **Load Edits** refuses the data of a separated piece. Use the actor functions for pieces.
- Each function returns false when it could not do its work. Check it.
