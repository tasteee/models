# Low-Poly Junkyard and Scrapyard

Low-poly junkyard pieces: a scrap metal heap, a crushed scrap bale stack, a rusty drum pallet, a scrap magnet crane, a corrugated shack office, a chain-link salvage yard gate, an old appliance pile, a sheet metal stack, an engine block on a stand, a scrap-built guard dog house and a hubcap fence wall. In this set: Scrap Metal Heap (JY-SH), Crushed Scrap Bale Stack (JY-BL), Rusty Drum Pallet (JY-DR), Scrap Magnet Crane (JY-MC), Corrugated Shack Office (JY-OF), Chain-Link Salvage Yard Gate (JY-GT), Old Appliance Pile (JY-AP), Sheet Metal Stack (JY-SS), Engine Block on Stand (JY-EB), Scrap-Built Guard Dog House (JY-DH), Hubcap Fence Wall (JY-HC). The main models are about 3,256 to 13,392 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The magnet crane Jib turns about Y on the mast top with its cab Glass nested inside; the shack office Door swings about Y; the two salvage gate leaves (Gate left, Gate right) swing about Y on their hinge posts; the Engine rolls about X on its stand head. The shack lamp is a Glow node, the crane cab and office window are Glass nodes, and the dog bowl water is a Water node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Junkyard-and-Scrapyard-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
