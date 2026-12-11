# Low-Poly Bus Stops

Three low-poly bus stop pieces: a glass city shelter with an ad panel, a bus stop sign pole and a wooden country shelter. In this set: Glass Bus Shelter (BS-GS), Bus Stop Sign Pole (BS-SP), Wooden Bus Shelter (BS-WS). The main models are about 556 to 929 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The open side faces +Z, toward the street. Glass uses a see-through material. The ad panel and the sign face are their own nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bus-Stops-all-3.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
