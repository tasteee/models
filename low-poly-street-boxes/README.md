# Low-Poly Street Boxes

Seven low-poly curbside boxes: a coin newspaper box, a free paper box, a mail drop box, single and double parking meters, a parking pay station and a phone booth. In this set: Coin Newspaper Box (SX-NC), Free Paper Box (SX-NF), Mail Drop Box (SX-MD), Parking Meter (SX-PM), Double Parking Meter (SX-PD), Parking Pay Station (SX-PK), Phone Booth (SX-PB). The main models are about 251 to 1,100 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). Fronts face +Z. Newspaper doors and the mail chute tip down on a bottom hinge (revolute about X); the phone booth door swings about Y. Meter displays and the pay station screen are glowing nodes. Lettering is plain, with no logos.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Street-Boxes-all-7.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
