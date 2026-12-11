# Low-Poly Apiary and Bee Farm

Low-poly apiary and bee farm pieces: a Langstroth beehive stack, a top-bar beehive on legs, a hand-crank honey extractor, a bee smoker on a tool stand, a honeycomb frame rack, a honey jar stall, a beekeeper suit on a hook stand, a honey uncapping tank, a beeswax candle bench, a lavender planter box and straw skeps on a bench. In this set: Langstroth Beehive Stack (AP-LH), Top-Bar Beehive on Legs (AP-TB), Hand-Crank Honey Extractor (AP-HE), Bee Smoker on Tool Stand (AP-SM), Honeycomb Frame Rack (AP-FR), Honey Jar Stall (AP-HS), Beekeeper Suit on Hook Stand (AP-BS), Honey Uncapping Tank (AP-UT), Beeswax Candle Bench (AP-WM), Lavender Planter Box (AP-LP), Straw Skeps on Bench (AP-SK). The main models are about 2,656 to 15,028 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The Langstroth outer cover, the top-bar hive roof, the smoker lid and the candle pot lid each open about X on a back hinge; the extractor crank spins about X and its frame basket spins about Y; the uncapping tank gate handle swings about X. The extractor half-lid is a Lid glass node, the beekeeper veil is a Glass node, the bee water dish is a Water node and the hot plate coil is a Glow node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Apiary-and-Bee-Farm-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
