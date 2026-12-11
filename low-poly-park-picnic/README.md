# Low-Poly Park and Picnic

Low-poly park and picnic pieces: two picnic tables, a gazebo, a pedestal grill, a drinking fountain, a tiered fountain, an entrance sign, a trail map kiosk, a picnic blanket with a basket and a horseshoe pit. In this set: Picnic Table (PK-PT), Hexagon Picnic Table (PK-HT), Park Gazebo (PK-GZ), Park Pedestal Grill (PK-PG), Drinking Fountain (PK-DF), Tiered Fountain (PK-TF), Park Entrance Sign (PK-ES), Trail Map Board (PK-TM), Picnic Blanket with Basket (PK-PB), Horseshoe Pit (PK-HP). The main models are about 220 to 1,516 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. Fountain water is its own Water node. The picnic basket lid opens on its back edge.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Park-and-Picnic-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
