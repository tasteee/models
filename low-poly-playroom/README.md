# Low-Poly Playroom

Fourteen low-poly playroom pieces for a kids' room: a toy chest, a toy shelf with bins, a rocking horse, a dollhouse, a play kitchen, a teepee, a ball pit, a kids' table and chairs, an art easel, a ride-on car, a play tunnel, a puppet theater, a front-facing bookshelf and a foam play mat. In this set: Toy Chest (KP-TC), Toy Shelf with Bins (KP-TS), Rocking Horse (KP-RH), Dollhouse (KP-DH), Play Kitchen (KP-PK), Teepee Play Tent (KP-TP), Ball Pit (KP-BP), Kids Table and Chairs (KP-KT), Art Easel (KP-EA), Ride-On Toy Car (KP-RC), Play Tunnel (KP-PT), Puppet Theater (KP-PU), Front-Facing Bookshelf (KP-BD), Foam Play Mat (KP-PM). The main models are about 408 to 8,096 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin). The front faces +Z. Moving parts are separate nodes with their origin on the hinge, track or axle, listed as joints in the sidecar: the toy chest lid and oven door are revolute about X, the kitchen cabinet door is revolute about Y, the shelf bins slide out along Z, the ride-on car axles roll about X and the whole rocking horse rocks about X around the center of its rockers.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Playroom-all-14.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
