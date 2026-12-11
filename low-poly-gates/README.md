# Low-Poly Gates

Low-poly gates that match the low-poly fences: walk gates for the picket, privacy, chain-link and wrought iron styles, a five-bar farm gate, and double driveway gates in wrought iron and cedar. In this set: White Picket Walk Gate (GT-PK), Cedar Privacy Walk Gate (GT-PV), Chain-Link Walk Gate (GT-CL), Wrought Iron Walk Gate (GT-WI), Five-Bar Farm Gate (GT-FM), Wrought Iron Double Driveway Gate (GT-ID), Cedar Privacy Double Drive Gate (GT-PD). The main models are about 336 to 1,208 triangles, in the same low-poly style as the low-poly furniture.

Gates use the same span-start origin as the fences and fill the gap between two posts: walk gates fill a 1.2 m (4 ft) span, the farm gate and double gates a 3.6 m (12 ft) span. Posts are not included. Each leaf is its own node whose origin sits on its hinge axis, so the game can swing it by rotating that node about Y; the sidecar lists the hinge pivots as revolute joints.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Gates-all-7.jpg) or [catalog](catalog.json). See it [assembled](Fence-Styles-Assembled.jpg). Built procedurally in Blender through the CLI-Anything Blender harness.
