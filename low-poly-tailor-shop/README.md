# Low-Poly Tailor Shop

Low-poly tailor shop pieces: a cutting table with fabric and shears, a fabric bolt shelf, a thread spool rack on a drawer cabinet, an industrial sewing machine table, a steam press, a suit jacket on a tailor form, a button counter with a display case, a fitting podium with a three-way mirror, a garment rack of finished suits, a fuller six-suit garment rack, a hat and coat stand and a hanging shears shop sign. In this set: Tailor Cutting Table (TS-CT), Fabric Bolt Shelf (TS-FB), Thread Spool Wall Rack (TS-SR), Industrial Sewing Machine Table (TS-SM), Steam Press Machine (TS-SP), Suit on Tailor Form (TS-SF), Button Counter with Display Case (TS-BC), Fitting Podium with Three-Way Mirror (TS-FM), Garment Rack with Finished Suits (TS-GR), Full Garment Rack with Six Suits (TS-GF), Hat and Coat Stand (TS-HS), Tailor Hanging Shop Sign (TS-SG). The main models are about 1,712 to 11,268 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The sewing machine handwheel spins about X; the steam press Head pivots about X at its back post (shown half open); the two three-way mirror wings swing about Y on their hinges; the shop sign board swings about X under its bracket. The button counter display glass and jars are a Glass node; the sewing machine lamp and motor display and the press indicator lights are Glow nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Tailor-Shop-all-12.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
