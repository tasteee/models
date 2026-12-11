# Low-Poly Medieval Blacksmith

Low-poly medieval blacksmith pieces: leather bellows on a frame, a quench trough, a treadle grindstone, a tool and sword rack, a horseshoe display board, a coal bin with shovel, a chain hoist on an A-frame, a swage block on a stand, an armor display stand, a smith workbench with a leg vise and a hanging smithy sign. In this set: Leather Bellows on Frame (MB-BL), Quench Trough (MB-QT), Treadle Grindstone (MB-GW), Smithing Tool and Sword Rack (MB-TR), Horseshoe Display Board (MB-HS), Coal Bin with Shovel (MB-CB), Chain Hoist on A-Frame (MB-CH), Swage Block on Stand (MB-SW), Armor Display Stand (MB-AD), Smith Workbench with Leg Vise (MB-WB), Hanging Smithy Sign (MB-SG). The main models are about 1,796 to 6,020 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the wall sign's origin is at the bottom of its lowest part. The front faces +Z. The glowing blade in the quench trough is a Glow node and the trough and grindstone water are Water nodes. The bellows top board pumps, the grindstone wheel spins and its treadle rocks, the coal bin lid closes from its propped-open pose, the hoist hook swings, the vise handle turns and the shop sign swings.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Medieval-Blacksmith-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
