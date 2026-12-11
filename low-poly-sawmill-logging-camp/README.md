# Low-Poly Sawmill and Logging Camp

Low-poly sawmill and logging camp pieces: a circular sawmill carriage, a log deck with stacked logs, a crosscut saw and axe rack, a log flume on a trestle, a timber frame lean-to shed, a steam donkey winch, a stickered plank drying stack, a saw filing vise bench, a bunkhouse potbelly stove with a woodbox, a log round table with stump stools and a sawbuck with a log and bucksaw. In this set: Circular Sawmill Carriage (LG-CS), Log Deck with Stacked Logs (LG-LD), Crosscut Saw and Axe Rack (LG-XR), Log Flume on Trestle (LG-FL), Timber Frame Lean-To Shed (LG-LT), Steam Donkey Winch (LG-SD), Stickered Plank Drying Stack (LG-PS), Saw Filing Vise Bench (LG-SV), Bunkhouse Potbelly Stove and Woodbox (LG-PB), Log Round Table and Stump Stools (LG-RT), Sawbuck with Log and Bucksaw (LG-SB). The main models are about 2,064 to 10,160 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The sawmill blade (with its mandrel and pulley) and the steam donkey cable drum spin about Z; the steam donkey firebox door and the potbelly stove fire door swing about Y on their left edges, the stove door carrying its Door glass node. The flume stream is a Water node, lantern globes are Glass nodes and lantern flames, firebox coals and the stove fire are Glow nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Sawmill-and-Logging-Camp-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
