# Low-Poly Mailboxes

Six low-poly mailboxes for yards and streets: a black rural box on a wood post, a rural box on a white arm post, a brick column, a double box on a cross arm, a modern locking parcel box and a community cluster box. In this set: Rural Black Mailbox on Wood Post (MB-RB), Rural Mailbox on White Arm Post (MB-RW), Brick Column Mailbox (MB-BR), Double Mailbox on Cross-Arm Post (MB-DB), Modern Locking Parcel Box (MB-PL), Cluster Mailbox Unit (MB-CB). The main models are about 320 to 616 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The mail door faces +Z, the street side. Doors and flags that move are separate nodes with their origin on the hinge; the sidecar lists them as revolute joints. An `address` point marks where a house number fits.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Mailboxes-all-6.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
