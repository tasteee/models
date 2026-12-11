# Low-Poly Vineyard and Winery

Low-poly vineyard and winery pieces: a grape vine trellis row, an oak wine barrel rack, a basket grape press, a grape crusher-destemmer, a wine tasting bar counter, a wine rack wall, a stainless fermentation tank, harvest lug crates with grapes, a bottling and corking station, a wine cellar arched door and a champagne riddling rack. In this set: Grape Vine Trellis Row (VW-TR), Oak Wine Barrel Rack (VW-BR), Basket Grape Press (VW-BP), Grape Crusher Destemmer (VW-CR), Wine Tasting Bar Counter (VW-TB), Wine Rack Wall (VW-WR), Stainless Fermentation Tank (VW-FT), Harvest Lug Crates with Grapes (VW-LC), Bottling and Corking Station (VW-BC), Wine Cellar Arched Door (VW-CD), Champagne Riddling Rack (VW-RR). The main models are about 4,296 to 16,226 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The basket press ratchet spins about Y; the crusher flywheel spins about X; the fermentation tank manway door swings about Y on its left hinge and its valve lever turns about Y; the floor corker lever pulls about X; the cellar door swings outward about Y on its left edge. Wine glasses, the wine thief, the sight tube, the carboy and the lantern panes are Glass nodes; the lantern flame is a Glow node and the tank controller display is a Screen node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Vineyard-and-Winery-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
