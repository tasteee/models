# Architectural opening library

Two standalone collections, 50 windows and 50 doors or open frames. These are reusable models, not a change to the game editor. Existing assets and URLs are preserved.

| Collection | Families |
| --- | --- |
| Architectural windows | 10 single-wide, 10 double or extra-wide, 10 projecting bay/bow with seat decks, 10 gable/raked/triangular, 10 round/oval |
| Architectural doors | 10 single exterior, 10 single interior, 10 residential doubles, 10 specialty, 10 open frames |

## Game integration

- The single-wide window family uses the established **36 × 48 in** rough opening and **6 in** wall. Place the origin at the opening's bottom center. The default sill is **36 in** above the floor. See each sidecar for the measured mesh envelope.
- Door fit varies by model. The sidecars give exact rough openings, named leaf pivots and, where applicable, proposed opening shapes and mounts. An existing rectangular profile does not imply that every door assembly's swing or slide is wired.
- Wider, projecting, peaked, raked, circular, oval and arched openings need explicit editor profiles where not already supported. Read the measured opening dimensions and shape data instead of fitting the geometry by scaling a generic rectangle. A bay's seat has geometry but no sitting interaction or seat collider.
- Window glass is transparent and separate from trim. Door leaves, where applicable, have named transforms for game-side motion; there are no gameplay animations or colliders included. Keep the established game collision on existing profiles until the matching new cutouts and motions are implemented and tested.
- Finish changes reuse one model and named material slots. Staging thumbnails are renders of the models. Editable Blender sources are not committed.
