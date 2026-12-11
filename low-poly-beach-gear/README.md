# Low-Poly Beach Gear

Fourteen low-poly beach pieces: a striped beach chair, a wooden sun lounger, a striped and a thatched beach umbrella, a towel with flip-flops, a sandcastle, a bucket and spade, a surfboard in the sand, a boogie board, a beach ball, a picnic blanket with a basket, a tiki torch, a cabana and a lifeguard stand. In this set: Striped Beach Chair (BG-CH), Wooden Beach Lounger (BG-LG), Striped Beach Umbrella (BG-UM), Thatched Beach Umbrella (BG-UT), Beach Towel and Flip-Flops (BG-TW), Sandcastle (BG-SC), Bucket and Spade (BG-BS), Surfboard in the Sand (BG-SF), Boogie Board (BG-BB), Beach Ball (BG-BL), Picnic Blanket and Basket (BG-PB), Tiki Torch (BG-TT), Beach Cabana (BG-CB), Lifeguard Stand (BG-LS). The main models are about 240 to 1,232 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. The lounger backrest and the picnic basket lids are their own nodes on their hinges, listed as joints. The tiki torch flame is its own `Flames` node with a glowing material and a point light in the sidecar.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Beach-Gear-all-14.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
