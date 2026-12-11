# Low-Poly Chinese Tea House

Low-poly Chinese tea house pieces: a round banquet table with a lazy susan, a dim sum steamer stack, a dim sum trolley, a red silk lantern string, a moon gate wall, a tea counter with clay teapots, a carved folding screen, a tea canister curio shelf, a carved armchair pair with a tea table, a scroll painting on a stand and a koi lotus bowl planter. In this set: Round Banquet Table with Lazy Susan (CT-BT), Dim Sum Steamer Stack (CT-DS), Dim Sum Trolley (CT-TR), Red Silk Lantern String (CT-LS), Moon Gate Wall (CT-MG), Tea Counter with Clay Teapots (CT-TC), Carved Folding Screen (CT-FS), Tea Canister Curio Shelf (CT-CS), Carved Armchair Pair with Tea Table (CT-AC), Scroll Painting on Stand (CT-SP), Koi Lotus Bowl Planter (CT-KP). The main models are about 1,332 to 13,620 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the dim sum steamer stack is tabletop size. The front faces +Z. The lazy susan spins about Y; the steamer lid closes about X from its propped-open pose; the trolley door and the curio shelf doors swing about Y; the folding screen outer panels fold about Y on their hinges; the hanging scroll sways about X from its cord. The lantern silk is a Glow node and the lotus bowl water is a Water node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Chinese-Tea-House-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
