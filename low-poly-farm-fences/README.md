# Low-Poly Farm Fences

Low-poly farm fencing: barbed wire, woven wire and welded livestock panel spans, a wood line post, a steel T-post, an H-brace corner, a 12 ft tube steel gate and a cattle guard. In this set: Barbed Wire Fence, 10 ft (FF-BW), Woven Wire Field Fence, 10 ft (FF-WW), Welded Livestock Panel, 10 ft (FF-LP), Wood Line Post (FF-WP), Steel T-Post (FF-TP), H-Brace Corner Assembly (FF-HB), Tube Steel Farm Gate, 12 ft (FF-TG), Cattle Guard (FF-CG). The main models are about 118 to 496 triangles, in the same low-poly style as the low-poly furniture.

Fence pieces use the span-start origin of the other fence kits: a span runs along +X from the origin and its ends (x = 0 and x = 3 m) are post centers, marked by the `snap-start` and `snap-end` snap points. Spans carry no posts: put a wood line post or a T-post at every joint and the H-brace at corners and ends (its second post sits 2.4 m along the run). The gate fills a 3.6 m opening; its leaf is its own node with the origin on the hinge, listed as a revolute joint about Y. The cattle guard is floor-centered; traffic crosses it along Z.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Farm-Fences-all-8.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
