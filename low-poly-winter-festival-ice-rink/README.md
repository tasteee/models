# Low-Poly Winter Festival Ice Rink

Low-poly winter festival ice rink pieces: a rink dasher board segment, a rink corner segment, a skate rental counter, a skate bench with skates, an ice swan sculpture, a hot chestnut stand, an ice rink entrance arch, a penguin skate trainer, a warming barrel fire, a snow globe photo booth and a skate sharpening station. In this set: Rink Dasher Board Segment (WF-RB), Rink Corner Segment (WF-RC), Skate Rental Counter (WF-SR), Skate Bench with Skates (WF-SB), Ice Swan Sculpture (WF-IS), Hot Chestnut Stand (WF-CS), Ice Rink Entrance Arch (WF-FA), Penguin Skate Trainer (WF-PT), Warming Barrel Fire (WF-WB), Snow Globe Photo Booth (WF-SG), Skate Sharpening Station (WF-SS). The main models are about 2,436 to 14,852 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z; the rink boards face the ice on their front side, and the corner segment curves around its ice toward -X and -Z. The chestnut stand lid is its own node hinged at the back that swings shut about X, and the sharpening grinding wheel spins about X. String lights and bulbs are Lights nodes, fire coals are Glow and flames are Flames nodes, and the rink glass, ice swan, snow globe dome and spark shield are Glass nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Winter-Festival-Ice-Rink-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
