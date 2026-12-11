# Low-Poly Carnival and Fair

Low-poly carnival and fair pieces: a striped game booth, a ticket kiosk, a ring toss stand, a high striker, a kiddie carousel, a cotton candy cart, a duck pond game, a balloon dart wall, a prize plush stack, string lights and a kiddie Ferris wheel. In this set: Striped Carnival Game Booth (CF-GB), Carnival Ticket Kiosk (CF-TK), Ring Toss Stand (CF-RT), High Striker (CF-HS), Kiddie Carousel (CF-KC), Cotton Candy Cart (CF-CC), Duck Pond Game (CF-DP), Balloon Dart Wall (CF-BD), Prize Plush Stack (CF-PS), Carnival String Lights (CF-SL), Kiddie Ferris Wheel (CF-FW). The main models are about 1,884 to 17,612 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Bulbs and signs are their own Glow or Lights nodes, glass and water are their own nodes. The carousel platform, duck pond ducks, Ferris wheel and cart wheels spin, and the high striker puck slides up its rails. The Ferris wheel gondolas are nodes Car 1 to Car 6, children of the Wheel node, each pivoting at its hang point on the cross bar: to keep them level, set the X rotation of each car to minus the X rotation of the wheel.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Carnival-and-Fair-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
