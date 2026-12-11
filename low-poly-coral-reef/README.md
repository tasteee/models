# Low-Poly Coral Reef and Underwater Props

Low-poly coral reef and underwater props: a brain coral mound, a staghorn coral cluster, a purple sea fan, a tube sponge cluster, a giant clam, a kelp forest clump, a sea anemone on a rock, a rock with starfish and sea urchins, an old diving helmet on sand, a sunken stone arch with coral and a seagrass patch with shells. In this set: Brain Coral Mound (CR-BC), Staghorn Coral Cluster (CR-SH), Purple Sea Fan (CR-SF), Tube Sponge Cluster (CR-TS), Giant Clam (CR-GC), Kelp Forest Clump (CR-KF), Sea Anemone on Rock (CR-AN), Rock with Starfish and Sea Urchins (CR-RS), Old Diving Helmet on Sand (CR-DH), Sunken Stone Arch with Coral (CR-AR), Seagrass Patch with Shells (CR-SG). The main models are about 3,576 to 16,950 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on its own sandy base (floor-center origin), sized like the real thing in meters. The front faces +Z. The diving helmet ports and bubbles are Glass nodes and its faceplate glass is a Door glass node. The giant clam top shell opens on a back hinge, the helmet faceplate swings open on a side hinge, and the sea fan and kelp stalks sway.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Coral-Reef-and-Underwater-Props-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
