# Low-Poly Christmas Yard Lights

Eleven lit yard figures: candy cane stakes, a star stake, standing and grazing reindeer, spiral and cone trees, gift boxes, a snowflake, a walkway arch and a wire snowman. In this set: Lit Candy Cane Stake (XY-CC), Lit Candy Cane Path Set (XY-CP), Lit Star Stake (XY-ST), Lit Standing Reindeer (XY-RS), Lit Grazing Reindeer (XY-RG), Lit Spiral Tree (XY-SP), Lit Cone Tree (XY-CN), Lit Gift Boxes (XY-GB), Lit Snowflake Stake (XY-SF), Lit Walkway Arch (XY-AR), Lit Wire Snowman (XY-SN). The main models are about 456 to 14,196 triangles, in the same low-poly style as the other low-poly sets. Tagged `christmas`, `low-poly` and `claude`.

Each model is centered on X and Z and sits on the ground (floor-center origin). Parts are nodes: `Frame` (wire and stakes) and `Bulbs` (glowing materials named `Bulbs <color> · <name>`).

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly`, `claude` and `christmas`.

See the [rendered lineup](Low-Poly-Christmas-Yard-Lights-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
