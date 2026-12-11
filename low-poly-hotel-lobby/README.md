# Low-Poly Hotel Lobby

Low-poly grand hotel lobby pieces: a front desk, a brass luggage cart, armchairs, a Chesterfield sofa, a round tufted ottoman, a bell captain podium, elevator doors, a floor lamp, a potted palm, key and mail cubbies and a brochure stand. In this set: Hotel Front Desk (HL-FD), Brass Luggage Cart (HL-LC), Lobby Armchair Pair (HL-AC), Lobby Chesterfield Sofa (HL-SF), Round Tufted Ottoman (HL-OT), Bell Captain Podium (HL-BP), Elevator Doors (HL-ED), Lobby Floor Lamp (HL-FL), Lobby Potted Palm (HL-PP), Key and Mail Cubbies (HL-KC), Brochure Stand (HL-BR). The main models are about 588 to 6,052 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Glass, lamps, lit buttons and the desk screen are their own nodes. Luggage cart wheels spin and the elevator doors slide apart.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Hotel-Lobby-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
