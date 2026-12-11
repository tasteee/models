# Low-Poly Rooftop Props

Low-poly rooftop props: a rooftop AC condenser unit, a turbine whirlybird vent, a cluster of mushroom and gooseneck roof vents, a rooftop satellite dish on a ballast mount, a TV antenna mast, a roof access door hut, a hipped glass skylight, an HVAC duct run, an upblast exhaust fan, a solar panel array and a caged fixed roof ladder. In this set: Rooftop AC Condenser Unit (RT-AC), Turbine Roof Vent (RT-TV), Mushroom Roof Vents (RT-MV), Rooftop Satellite Dish (RT-SD), TV Antenna Mast (RT-AN), Roof Access Door Hut (RT-DH), Hipped Glass Skylight (RT-SK), Rooftop HVAC Duct Run (RT-HD), Upblast Exhaust Fan (RT-EF), Rooftop Solar Panel Array (RT-SP), Caged Roof Ladder (RT-LD). The main models are about 292 to 2,572 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the roof (floor-center origin), sized like the real thing. The front faces +Z. Moving parts: the condenser and exhaust fan Fan spins about the vertical axis, the turbine vent Turbine spins, the satellite Dish turns on its mast, the TV Antenna turns on its rotor, the access hut Door swings open and the ladder Guard door swings open. Special nodes: the skylight glazing is Glass and the access hut wall light is Glow.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Rooftop-Props-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
