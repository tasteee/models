# Low-Poly Roadside Motel

Low-poly retro roadside motel pieces: a motel pylon sign, a room door with a window, an ice machine, a snack vending machine, an office check-in counter, a room bed with a headboard, a nightstand with a lamp and phone, an upper walkway bay with railing, an outdoor steel stair, a pair of shell-back lawn chairs and a dresser with a CRT TV. In this set: Motel Pylon Sign (RM-PS), Motel Room Door with Window (RM-RD), Motel Ice Machine (RM-IM), Motel Snack Vending Machine (RM-VM), Motel Office Check-in Counter (RM-OC), Motel Room Bed (RM-BD), Motel Nightstand with Lamp and Phone (RM-NS), Motel Upper Walkway Bay (RM-BR), Motel Outdoor Steel Stair (RM-ST), Retro Shell-back Lawn Chairs (RM-LC), Motel Dresser with TV (RM-TV). The main models are about 1,720 to 11,200 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Sign letters, bulbs, porch lights, the downlight, the lamp shade and the vending header are Glow nodes, the window and vending fronts Glass nodes, and the vending display, clock digits and TV screen Screen nodes. The room door swings in, the ice bin door flips up, the vending flap pushes in, and the nightstand and dresser drawers slide out.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Roadside-Motel-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
