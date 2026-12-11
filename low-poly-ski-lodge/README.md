# Low-Poly Ski Lodge

Low-poly ski lodge pieces: a fieldstone hearth with a log fire, a ski rack, snowshoes in a drift, a log armchair, a log sofa with buffalo-check cushions, a hot cocoa station, an antler chandelier, a boot dryer, a trail map sign, a log coffee table on a fur rug and a firewood rack. In this set: Stone Hearth Fireplace (SK-HF), Ski Rack with Skis (SK-SR), Snowshoes in a Drift (SK-SS), Log Frame Leather Armchair (SK-AC), Log Sofa with Plaid Cushions (SK-SF), Hot Cocoa Station (SK-CS), Antler Chandelier (SK-AL), Boot Dryer with Ski Boots (SK-BD), Trail Map Sign (SK-TM), Log Coffee Table and Fur Rug (SK-CT), Firewood Rack and Chopping Block (SK-WP). The main models are about 1,968 to 16,260 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Fire flames are a Flames node, embers, lanterns and the dryer light a Glow node, chandelier bulbs a Lights node and the marshmallow jar a Glass node. The cocoa station's right cabinet door opens. The chandelier's origin is its lowest point.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Ski-Lodge-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
