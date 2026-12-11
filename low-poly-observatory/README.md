# Low-Poly Observatory and Space Center

Low-poly observatory and space center pieces: an observatory dome building with a turning dome, a great refractor telescope on a pier, an amateur telescope on a tripod, a curved mission control desk, a model rocket on its launch pad, a large satellite dish, a planetarium star projector, a star chart board, an astronaut suit on a stand, a meteorite on a plinth and a brass orrery. In this set: Observatory Dome Building (OB-DM), Great Refractor Telescope (OB-RF), Amateur Telescope on Tripod (OB-AT), Mission Control Desk (OB-MC), Model Rocket on Launch Pad (OB-MR), Large Satellite Dish (OB-SD), Planetarium Star Projector (OB-PP), Star Chart Board (OB-SC), Astronaut Suit on Stand (OB-AS), Meteorite on Plinth (OB-MP), Brass Orrery (OB-OR). The main models are about 906 to 3,964 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. Moving parts: the observatory Dome spins about the vertical axis with the telescope inside it and its Door swings; the refractor and amateur telescope Tube tilts about X; the satellite Dish tilts in elevation about X; the planetarium Projector tilts in its fork; the orrery Arms spin around the sun. Special nodes: mission control displays and buttons are Screen, the star chart stars and the orrery sun are Glow, and the meteorite case is Glass.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Observatory-and-Space-Center-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
