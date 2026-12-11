# Low-Poly Traffic Signals

Five low-poly traffic signal pieces: a pole-mounted traffic light, a mast arm traffic light with a street name sign, a pedestrian signal with a push button, a school zone flasher and a signal control cabinet. In this set: Pole-Mounted Traffic Light (TS-PM), Mast Arm Traffic Light (TS-MA), Pedestrian Signal with Push Button (TS-PD), School Zone Flasher (TS-FB), Signal Control Cabinet (TS-CB). The main models are about 320 to 1,496 triangles, in the same low-poly style as the low-poly furniture.

Signals face +Z. Every lamp is its own node with its own glowing material: `Red lamp`, `Yellow lamp`, `Green lamp`, `Walk lamp`, `Don't walk lamp` and `Beacon lamp`, so the game can switch them on and off by hiding the node or dimming the material. The sidecar lists a small point light at each lens, named after its color. The mast arm keeps its origin at the pole center (`pole-base`) with the arm reaching along +X; the others are floor-centered. The push button and the cabinet door are joints.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Traffic-Signals-all-5.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
