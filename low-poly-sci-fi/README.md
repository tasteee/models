# Low-Poly Sci-Fi Props

Low-poly sci-fi props: a control console, a cargo crate, a cryo pod, a blast door, a comm antenna, a reactor core, a hologram table, a wall terminal, fuel canisters and a med bay bed. In this set: Sci-Fi Control Console (SF-CC), Sci-Fi Cargo Crate (SF-CR), Cryo Pod (SF-CP), Sliding Blast Door (SF-BD), Comm Antenna (SF-CA), Reactor Core (SF-RC), Hologram Table (SF-HT), Wall Terminal (SF-WT), Fuel Canisters (SF-FC), Med Bay Bed (SF-MB). The main models are about 284 to 1,052 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized for a human crew. The front faces +Z. Screens and lights are their own nodes. The blast door panels slide, the cryo pod canopy opens and the antenna dish turns.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Sci-Fi-Props-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
