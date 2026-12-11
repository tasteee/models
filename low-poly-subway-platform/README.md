# Low-Poly Subway Station Platform

Low-poly subway station platform pieces: a tripod turnstile, a ticket vending machine, a platform bench, a tiled column with a station sign, an overhead arrival board, a platform edge with a tactile strip, a stairway with railings and globe lamps, a trash and recycling bin pair, a wall map frame, an emergency call box with a fire extinguisher cabinet and a rail track section with a third rail. In this set: Subway Turnstile with Tripod Arms (SW-TS), Subway Ticket Vending Machine (SW-TV), Subway Platform Bench (SW-PB), Tiled Column with Station Sign (SW-TC), Overhead Arrival Board (SW-AB), Platform Edge with Tactile Strip (SW-PE), Stairway with Railings and Globe Lamps (SW-SE), Trash and Recycling Bin Pair (SW-TR), Subway Wall Map Frame (SW-WM), Emergency Call Box and Fire Extinguisher Cabinet (SW-EC), Rail Track Section with Third Rail (SW-RT). The main models are about 844 to 11,028 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing in meters; the arrival board origin is at the bottom of its housing with the ceiling rods rising above. The front faces +Z. Displays, card readers and lights are Screen nodes, the globe lamps, beacon and EXIT letters are Glow nodes, the map glass is a Glass node and the extinguisher door glass is a Door glass node. The turnstile arms spin on their tilted hub and the extinguisher cabinet door swings open.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Subway-Station-Platform-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
