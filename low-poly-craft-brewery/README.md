# Low-Poly Craft Brewery

Low-poly craft brewery pieces: a brew kettle with platform, a conical fermenter, a mash tun, a grain mill with hopper, a keg rack, a taproom tap wall, a hop trellis planter, a tasting flight paddle, a taproom high-top table, a canning line segment and a growler and merch shelf. In this set: Brew Kettle with Platform (BR-BK), Conical Fermenter (BR-CF), Mash Tun (BR-MT), Grain Mill with Hopper (BR-GM), Keg Rack (BR-KR), Taproom Tap Wall (BR-TW), Hop Trellis Planter (BR-HP), Tasting Flight Paddle (BR-TF), Taproom High-Top Table (BR-HT), Canning Line Segment (BR-CL), Growler and Merch Shelf (BR-GS). The main models are about 2,328 to 10,264 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The brew kettle manway 'Lid' swings about X on its back hinge; the mash tun spent-grain 'Door' swings about Y on its side hinge; the grain mill 'Wheel' spins about X. Glasses and sight glasses are Glass nodes; the fermenter controller and canning line touch screen are Screen nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Craft-Brewery-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
