# Low-Poly Curbs and Crosswalks

Six low-poly road edge pieces: a straight curb and gutter, a corner curb, a curb ramp with a warning pad, crosswalk stripes, a manhole cover and a storm drain inlet. In this set: Straight Curb and Gutter (CC-CS), Corner Curb and Gutter (CC-CC), Curb Ramp (CC-CR), Crosswalk Stripes (CC-XW), Manhole Cover (CC-MH), Storm Drain Inlet (CC-SD). The main models are about 28 to 2,036 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). Curbs run along X with the road side at +Z and the curb top 15 cm up; the straight curb is 2 m long and the storm drain 1.8 m, so pieces line up end to end. The manhole cover and the drain grate are their own nodes; the cover lifts on a prismatic joint.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Curbs-and-Crosswalks-all-6.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
