# Low-Poly Theater Backstage

Low-poly theater backstage pieces: a double makeup mirror station, a period costume rack, an open prop trunk, a rope fly rail with sandbags, a painted scenery flat with brace, a follow spotlight on a stand, a ghost light, a stage manager's prompt desk, a fog machine, a prop table with taped outlines and a wig head shelf. In this set: Double Makeup Mirror Station (BS-MM), Period Costume Rack (BS-CR), Open Prop Trunk (BS-PT), Rope Fly Rail with Sandbags (BS-FR), Painted Scenery Flat with Brace (BS-SF), Follow Spotlight on Stand (BS-FS), Ghost Light (BS-GL), Stage Manager's Prompt Desk (BS-SM), Fog Machine (BS-FM), Prop Table with Taped Outlines (BS-PB), Wig Head Shelf (BS-WH). The main models are about 1,736 to 12,696 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The prop trunk 'Lid' is built open and swings shut about X on its back hinge; the follow spot 'Yoke' pans about Y on the column with the 'Barrel' nested inside it tilting about X, and the lens Glow nested in the barrel. Mirror bulbs, the spotlight lens, the ghost light bulb, cue lights, desk lamps and remote buttons are Glow nodes; the prompt desk monitor is a Screen node; the prop table lantern pane is a Glass node; the fog machine's cloud is a translucent Fog node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Theater-Backstage-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
