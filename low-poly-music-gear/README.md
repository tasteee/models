# Low-Poly Music Gear

Low-poly music gear for a band room, a studio or a small venue: guitars on stands, amps, a drum kit, a keyboard and an upright piano, a microphone, a monitor wedge, a PA speaker and a small stage with lights. In this set: Electric Guitar on Stand (MG-EG), Acoustic Guitar on Stand (MG-AG), Guitar Combo Amp (MG-CA), Bass Amp Stack (MG-BA), Drum Kit (MG-DK), Keyboard on Stand (MG-KB), Upright Piano (MG-UP), Microphone on Boom Stand (MG-MS), Stage Monitor Wedge (MG-MW), PA Speaker on Pole (MG-PA), Small Stage with Lights (MG-SS). The main models are about 84 to 3,124 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin). The front faces +Z (the audience side; the monitor wedge faces back toward the performer). Guitars are their own node, separate from their stands. The piano fallboard is its own node with its origin on its hinge, listed as a revolute joint about X, and the bench is its own node. Stage lights are a separate glowing node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Music-Gear-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
