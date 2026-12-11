# Low-Poly Korean BBQ

Low-poly Korean barbecue restaurant pieces: a grill table with a copper hood, a banchan side dish tray, a lift-seat storage bench, an onggi kimchi crock cluster, a rice cooker station, a glass door drinks cooler, a standing menu board with a tiled roof, a table utensil set, a raw meat platter, a stone bowl serving cart and a charcoal fire pot cart. In this set: Grill Table with Copper Hood (KB-GT), Banchan Side Dish Tray (KB-BC), Lift-Seat Storage Bench (KB-LB), Onggi Kimchi Crock Cluster (KB-OC), Rice Cooker Station (KB-RC), Glass Door Drinks Cooler (KB-DF), Standing Menu Board with Roof (KB-MB), Table Utensil Set (KB-UH), Raw Meat Platter (KB-MP), Stone Bowl Serving Cart (KB-DS), Charcoal Fire Pot Cart (KB-CB). The main models are about 1,596 to 13,788 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The storage bench 'Lid', the rice cooker 'Lid' and the utensil box 'Lid' open about X on their back hinges; the cooler 'Door' swings about Y on its left hinge with 'Door glass' nested inside. Glowing coals, lanterns, signs and displays are Glow nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Korean-BBQ-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
