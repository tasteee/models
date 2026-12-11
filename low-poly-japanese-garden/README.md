# Low-Poly Japanese Garden and Teahouse

Low-poly Japanese garden and teahouse pieces: a stone toro lantern, a red torii gate, an arched red bridge, a koi pond, a chabudai tea table with zabuton cushions, a bamboo fence panel, a shishi-odoshi bamboo fountain, a raked zen gravel bed, a teahouse engawa porch with shoji screens, a tsukubai water basin and a sakura bonsai on a stand. In this set: Stone Toro Lantern (JG-TL), Red Torii Gate (JG-TG), Arched Red Bridge (JG-BR), Koi Pond (JG-KP), Chabudai Tea Table (JG-CT), Bamboo Fence Panel (JG-BF), Shishi-odoshi Fountain (JG-SO), Zen Gravel Garden (JG-ZG), Teahouse Engawa Porch (JG-EP), Tsukubai Water Basin (JG-TS), Sakura Bonsai on Stand (JG-BN). The main models are about 1,092 to 5,388 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. Lantern lights are a Glow node, pond, basin and fountain water a Water node. The shishi-odoshi rocker tube tilts on its pin, and the left shoji screen of the porch slides open along X.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Japanese-Garden-and-Teahouse-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
