# Low-Poly Golf Course

Low-poly golf course props: a putting green with cup and flag pin, a tee box with ball washer and bench, a golf bag on its stand with clubs, a sand bunker with rake, a driving range ball dispenser, a range hitting mat with ball bucket, yardage marker posts, a hole info sign with map, a starter's booth, a tournament leaderboard and a practice net cage. In this set: Putting Green with Cup and Flag Pin (GC-PG), Tee Box with Ball Washer and Bench (GC-TB), Golf Bag on Stand with Clubs (GC-BS), Sand Bunker with Rake (GC-SB), Driving Range Ball Dispenser (GC-RD), Range Hitting Mat with Ball Bucket (GC-TM), Yardage Marker Posts (GC-YM), Hole Info Sign with Map (GC-HS), Starter's Booth (GC-SH), Tournament Leaderboard (GC-LB), Practice Net Cage (GC-NC). The main models are about 3,352 to 14,540 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The starter's booth 'Door' swings about Y on its hinge. The range dispenser window is a Glass node and its display a Screen node; the booth windows are a Glass node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Golf-Course-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
