# Low-Poly News Studio

Low-poly TV news studio pieces: a curved anchor desk, a pedestal studio camera with teleprompter, a lighting grid truss, a weather map video wall, a control room switcher console, an interview set, a tall director's chair, a rolling monitor stand, a camera jib crane, softbox and LED panel lights and a cable reel cart with floor kit. In this set: Curved Anchor Desk (NS-AD), Pedestal Studio Camera (NS-PC), Lighting Grid Truss (NS-LG), Weather Map Video Wall (NS-WW), Control Room Switcher Console (NS-SW), Interview Set (NS-IS), Tall Director's Chair (NS-DC), Rolling Monitor Stand (NS-RM), Camera Jib Crane (NS-JC), Softbox and LED Panel Lights (NS-SL), Cable Reel Cart and Floor Kit (NS-CR). The main models are about 1,526 to 8,332 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The studio camera 'Head' pans about Y on its column with the prompter Glass, the Screen and the Glow tally lights nested inside; the jib 'Arm' tilts about its pivot with its monitor Screen, lens Glass and tally Glow nested inside; the cable 'Reel' spins about X. Lit screens are Screen nodes, light bands, lenses and LEDs are Glow nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-News-Studio-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
