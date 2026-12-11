# Low-Poly Egyptian Tomb

Low-poly Egyptian tomb pieces: a painted sarcophagus, a seated pharaoh statue, a jackal-headed guardian statue, a hieroglyph wall panel, a canopic jar set, a granite obelisk, a golden throne, a papyrus column, an offering table with treasures, a bronze fire brazier and a sphinx statue. In this set: Painted Sarcophagus (EG-SA), Seated Pharaoh Statue (EG-PH), Jackal Guardian Statue (EG-JG), Hieroglyph Wall Panel (EG-HW), Canopic Jar Set (EG-CJ), Granite Obelisk (EG-OB), Golden Throne (EG-GT), Papyrus Column (EG-PC), Offering Table (EG-OT), Bronze Fire Brazier (EG-BZ), Sphinx Statue (EG-SX). The main models are about 2,476 to 6,188 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The sarcophagus lid is its own node hinged on its back edge and swings open. The brazier flames are their own Flames glow node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Egyptian-Tomb-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
