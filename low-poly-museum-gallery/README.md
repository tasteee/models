# Low-Poly Museum and Gallery

Low-poly museum and gallery pieces: a glass-top artifact case, a tall vitrine with an amphora, a marble bust on a pedestal, a marble statue on a plinth, retractable belt stanchions, a framed painting on an easel, a leather gallery bench, a raptor skeleton display, an exhibit info stand, an audio guide kiosk and gallery track spotlights. In this set: Glass-Top Display Case (MG-DC), Tall Vitrine with Amphora (MG-VT), Marble Bust on Pedestal (MG-BU), Marble Statue on Plinth (MG-ST), Retractable Belt Stanchions (MG-RB), Framed Painting on Easel (MG-PE), Gallery Bench (MG-GB), Raptor Skeleton Display (MG-RX), Exhibit Info Stand (MG-IP), Audio Guide Kiosk (MG-AG), Gallery Track Spotlights (MG-TS). The main models are about 492 to 3,720 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Glass, lights and the kiosk screen are their own nodes. The display case lid hinges open and the vitrine door swings; the track spotlights hang from their cables, so place them at ceiling height.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Museum-and-Gallery-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
