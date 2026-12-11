# Low-Poly Taqueria

Low-poly taqueria pieces: a taco counter with a salsa bar, a papel picado banner string, a star pinata on a hanging stand, a comal griddle station, a tortilla press with tortillas, a molcajete with guacamole, an agua fresca dispenser counter, a cantina table with painted chairs, a talavera-style planter with an agave, a hanging chalk menu board on a post and a trompo al pastor spit station. In this set: Taco Counter with Salsa Bar (TQ-TC), Papel Picado Banner String (TQ-PP), Star Pinata on Hanging Stand (TQ-PN), Comal Griddle Station (TQ-CG), Tortilla Press with Tortillas (TQ-TS), Molcajete with Guacamole (TQ-MO), Agua Fresca Dispenser Counter (TQ-AF), Cantina Table with Painted Chairs (TQ-CT), Talavera-Style Planter with Agave (TQ-TL), Hanging Chalk Menu Board on Post (TQ-MB), Trompo Al Pastor Spit Station (TQ-TR). The main models are about 1,804 to 14,832 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the tortilla press and the molcajete are tabletop size. The front faces +Z. The pinata swings about X on its rope; the tortilla press top plate and lever open about X; the menu board Sign swings about X on its chains; the trompo spins about Y. Sneeze guard and jar glass are Glass nodes, the burner flames a Flames node and the infrared heater a Glow node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Taqueria-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
