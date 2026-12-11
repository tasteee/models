# Low-Poly Tennis Club

Low-poly tennis club pieces: an umpire high chair, a ball machine on wheels, a players' bench with shade, a racket stringing machine, ball hopper baskets, a courtside flip scoreboard, a clay court roller and drag brush, a ball can pyramid display, a net post with winder crank, a line judge chair with umbrella and a pro shop racket display rack. In this set: Umpire High Chair (TC-UC), Ball Machine on Wheels (TC-BM), Players' Bench with Shade (TC-PB), Racket Stringing Machine (TC-SM), Ball Hopper Baskets (TC-BH), Courtside Flip Scoreboard (TC-FS), Clay Court Roller and Drag Brush (TC-CR), Ball Can Pyramid Display (TC-BC), Net Post with Winder Crank (TC-NW), Line Judge Chair with Umbrella (TC-LJ), Pro Shop Racket Display Rack (TC-RD). The main models are about 1,728 to 16,148 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The ball machine 'Wheels' spin about X; the stringing machine 'Turntable' spins about Y; the hopper 'Handle left' and 'Handle right' fold down about Z on their side pivots; the scoreboard 'Card' flips about X on its rod; the court 'Roller' spins about X and its 'Handle' tilts about X on the axle; the net post 'Crank' turns about Z. The stringing machine display is a Screen node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Tennis-Club-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
