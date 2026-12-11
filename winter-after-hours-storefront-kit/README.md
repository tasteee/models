# After-hours storefronts

Closed decoration for everyday shops: a rolled-down open-grid display grille, two-bank privacy slats, a solid double-entry shutter, a generic indoor OPEN sign, and a warm caged exterior bulkhead. These are stylized art props, not surveyed historical storefronts.

## Place and control

- Grille and blinds: same 96 × 60 rough-opening bottom center as the existing frame, +Y up and +Z street-facing in glTF. Pieces are behind the rear wall plane, not replacing glass or frame.
- Double-entry shutter: same 76 × 84 rough-opening bottom center as the published double frame art. No moving shutter, no new collision. Don't put an active swing door through the static closed screen. The fifth model doesn’t define a new game portal profile.
- OPEN marker: 18 × 8 in housing, origin centered at rear mounting face; face projects into +Z. Mount indoors behind glass (example rear mount Z = −0.0762 m relative to opening center). Configure `WinterAfter_Open_Emission` per instance. Bundled default **off**. The on thumbnail is a demonstration override.
- Bulkhead: 8 × 12 in rear plate, origin centered at wall face, +Z to street. Warm lens `WinterAfter_Bulkhead_Emission` starts **on**. A named `mount::emitter` node points down in game-space (direction documented in metadata) if the renderer chooses to add a lamp. No punctual light is embedded.

See [fit proof](fit-data.json) for successful geometry imports and checked clearances against actual opening GLBs. The game still owns state, collision and lighting.

![Assembled props](After-Hours-Storefronts-Assembled.jpg)
