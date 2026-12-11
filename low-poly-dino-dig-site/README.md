# Low-Poly Dino Dig Site

Low-poly dinosaur dig site pieces: an excavation grid pit with a half-buried skeleton, a long-neck skeleton display, a T-rex skull on a plinth, a sifting screen on sawhorses, a field tent with a finds table, a plaster-jacketed fossil on a pallet, a tool crate, bones laid out on a tarp, an ammonite fossil stone, an amber specimen case and a dig site sign post. In this set: Dino Dig Excavation Grid Pit (DD-EP), Dino Dig Long-Neck Skeleton Display (DD-LN), Dino Dig T-Rex Skull on Plinth (DD-TS), Dino Dig Sifting Screen on Sawhorses (DD-SS), Dino Dig Field Tent with Finds Table (DD-FT), Dino Dig Plaster Jacketed Fossil on Pallet (DD-PJ), Dino Dig Tool Crate (DD-TC), Dino Dig Bones Laid Out on Tarp (DD-BT), Dino Dig Ammonite Fossil Stone (DD-AM), Dino Dig Amber Specimen Case (DD-AC), Dino Dig Site Sign Post (DD-SP). The main models are about 1,576 to 11,980 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the tool crate and amber case are tabletop size. The front faces +Z. The T-rex lower jaw opens about Z at its back hinge; the sifting screen rocks about Z on its right sawhorse; the tool crate lid is built propped open and swings shut about X; the amber case lid opens about X with its Lid glass node nested inside. The amber pieces and hand lens are a Glass node and the tent lantern is a Glow node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Dino-Dig-Site-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
