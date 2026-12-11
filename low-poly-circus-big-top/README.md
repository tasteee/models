# Low-Poly Circus Big Top

Low-poly circus big top pieces: a striped big top tent, a ring curb with sawdust, a ringmaster podium, a star pedestal trio, a trapeze rig with safety net, tightrope stands, a human cannon on a turntable stand, a strongman globe barbell, a juggling prop trunk, a circus bass drum on a stand and a flaming jump hoop. In this set: Circus Big Top Tent (CB-BT), Circus Ring Curb with Sawdust (CB-RC), Ringmaster Podium (CB-RP), Circus Star Pedestal Trio (CB-SP), Circus Trapeze Rig (CB-TR), Circus Tightrope Stands (CB-TW), Human Cannon on Turntable Stand (CB-HC), Strongman Globe Barbell (CB-SB), Juggling Prop Trunk (CB-JT), Circus Bass Drum on Stand (CB-BD), Flaming Jump Hoop (CB-FH). The main models are about 2,340 to 6,448 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The jump hoop flames are a Flames glow node. The tent pennant swings, the ring gate swings open, the trapeze swings, the cannon barrel tilts and the trunk lid opens.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Circus-Big-Top-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
