# Low-Poly Arctic Outpost

Low-poly arctic outpost pieces: a snow block igloo, a polar pyramid tent, a weather station mast, an ice core sample rack, a fuel drum cluster, a radio desk with antenna, a research hut module, a snow measuring stake set, a supply crate pallet, a route flag marker cluster and a kerosene heater. In this set: Snow Block Igloo (AR-IG), Polar Pyramid Tent (AR-PT), Weather Station Mast (AR-WS), Ice Core Sample Rack (AR-IC), Fuel Drum Cluster (AR-FD), Radio Desk with Antenna (AR-RD), Research Hut Module (AR-RH), Snow Measuring Stake Set (AR-SS), Supply Crate Pallet (AR-SC), Route Flag Marker Cluster (AR-FM), Kerosene Heater (AR-KH). The main models are about 2,332 to 6,444 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The weather station anemometer and wind vane spin about Y; the research hut Door swings about Y with its Door glass nested inside; the kerosene heater Handle folds about X. The ice window and hut portholes are Glass nodes, the door lamp a Lights node, and beacons, radio displays and the heater burner are Glow nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Arctic-Outpost-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
