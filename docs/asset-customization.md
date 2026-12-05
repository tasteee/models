# Asset customization: one base model, many instances

**Status: production and implementation specification.** The viewer and game do not gain these controls from this document alone. New assets should expose the zones and options called for in their briefs. Existing models and saved placements stay valid; nothing requires a bulk retrofit.

## Use established game-art techniques

This is not a proposal for a custom rendering engine. Use the equivalents already available in the target renderer:

- **Parameterized materials:** Expose tint and texture parameters on named slots. Use UVs and channel or region masks for localized color and livery. See [Unreal's instanced materials](https://dev.epicgames.com/documentation/unreal-engine/instanced-materials-in-unreal-engine?lang=en-US) and [Three.js standard materials](https://threejs.org/docs/pages/MeshStandardMaterial.html).
- **Decals or authored overlays:** Use decals where the renderer and asset support them. On bending clothing, favor a UV-mapped graphic on the garment so it follows the deformation instead of projecting from world space.
- **Mesh swaps and node visibility:** Author real shape changes as fitted pieces; make a lace band and a cotton band interchangeable at the designated seam, not procedurally re-meshed in the game.
- **Media textures:** Use a normal display material fed by the existing image/video texture path, such as [Three.js VideoTexture](https://threejs.org/docs/pages/VideoTexture.html). It isn't a separate type of model.
- **Small asset contract, not a new format:** Reuse glTF/GLB, the existing catalog and sidecar, and the target engine's native material and mesh features. The repo-specific work is naming the editable slots, defining allowed controls/defaults, exposing them in the UI, and saving per-instance choices. Add metadata only where needed to describe those controls. Don't build a universal runtime shader or new editor framework to prove the first asset.

## 1. Author separate controls for separate jobs

| Control | What changes | What the artist supplies |
|---|---|---|
| Color | Any supported color on a specific surface, without changing the mesh | Stable slot or region ID and tint-ready maps. Keep wear, shading, grain, and other non-tintable regions separate. |
| Pattern | Repeatable plaid, dots, chevrons, checks, stripes, etc. | Reusable tile or mask; mapped regions with UVs, sensible scale and direction, and independent pattern colors where authored. |
| Graphic | One placed logo, star, phrase, number, or livery detail | A placement zone with bounds and an authored projection or UV mapping. The same graphic can use compatible placements on different assets. |
| Part | Switch actual lace, cotton band, or a bare finished edge | Authored alternatives fitted to the same join. Use optional nodes where appropriate; if removal exposes an unfinished edge, author the no-part option too. |
| Media surface | Still image, animated image, or video on a screen | A dedicated mapped screen surface with aspect ratio, an off state, and emission separated from the bezel and glass. |

A **preset** is a named combination of these settings, not another copy of the mesh. Start with one finished default GLB that looks correct even in a plain viewer. Separate the base material, masks and graphics so a new body color doesn't also tint white stripes or a logo. Prefer named, artist-authored choices and safe defaults over exposing every internal material to users.

## 2. Example assets

- **Low-rise cheeky hipster:** One base cut with body fabric and trim independently tintable. The default is black fabric with white lace. Body color can be white while trim is pink; dots or plaid can repeat only on the fabric. A front-star and a back-wordmark are independent graphic placements, not whole-fabric prints. Lace, cotton band, and no trim are fitted options. Keep the fit and seam checks for every supported option; a different cut, body fit, or hanging drape is still authored geometry.
- **Car:** Independently address body paint and any overrideable panel such as the hood; leave tires, glass and chrome alone. A hood override replaces the hood's inherited body color. A two-stripe racing layout, a single pinstripe, and no stripe are approved options, with independent stripe color. Patterns such as polka dots cover only approved panels. Mask alignment must hold across panel seams and moving parts; no physical second shell solely to change paint.
- **TV:** Keep the cabinet and display separate. The “off” screen is the default. A still image, animated image, or video feeds the same mapped screen surface without changing the model or emissive frame settings. Start with still images; add animated formats and video when playback is supported. Preserve aspect ratio using the chosen fit mode, fall back to off/poster when unavailable, and pause moving media on hidden/unloaded screens. Use approved media references, not arbitrary external embeds; enforce format, size and playback limits, and don't publish user media by default.
- **Cat:** One body and rig can support black, orange, calico, and even a stylized zebra coat. Use an authored body-aligned mask for markings such as calico, and never recolor the eyes, nose or other unrelated regions as a side effect. Coat choices don't change the rig; different fur silhouettes or body shapes may need their own meshes.

## 3. Asset data vs. instance data

- **Asset definition:** Stable asset ID. Declare editable zones with stable IDs (e.g. `body-paint`, `hood`, `back-print`, `screen`), what type of control they accept, target slot/mask/part, allowed options, and defaults. Declare conflicts and dependencies where needed (e.g. trim color is unavailable when trim is set to none). Store named presets in the existing `variants` entries where applicable. Propose and test a backward-compatible extension for the richer zone definitions before making them machine-required; do not quietly change the published sidecar schema.
- **Instance:** Save the asset ID, optional preset ID, and only explicit overrides by zone ID. Store references to patterns, graphics or media instead of duplicating their bytes into every placement. Resolve defaults first, then the preset, then instance overrides. Missing options or media fall back predictably and must not prevent the base asset from loading.
- **Rendering:** Share the model geometry and reusable textures, but keep overrides per instance so repainting one car cannot repaint another. Where controls overlap, author masks and ordering: base material and tint, then pattern, then graphic overlays. Surface routing (e.g. a hood override or a TV display) must be explicit. Apply all compatible controls together; do not enumerate every combination as a GLB or preset. Small fixed sets can use bundled glTF material variants, but those aren't the runtime system for arbitrary colors, compositing, part switches, or playback.

## 4. First implementation passes

1. **Car pilot:** Verify the duplicate-looking models actually share geometry, UVs, pivots, and moving parts. Keep originals untouched. Prototype one base GLB with free body tint, independent hood color, a repeat pattern, and a racing stripe or pinstripe option. In the Zest viewer, show one card and expose only declared controls. Verify two differently configured copies side by side, no GLB reload per look, reset behavior, and save/reload of overrides in whichever app owns placements.
2. **Garment pilot:** Prove a reusable print on two compatible cuts, one localized graphic, independent body and trim colors, and lace/cotton/no-trim options on one cut. Inspect UV distortion, seams, exposed edges and fit with each option. Do not begin by exporting every color and print combination.
3. **Display and coat pilots:** Start with a still image on one TV, then add animated image/video playback separately. Test missing-media fallback and playback limits. Prove a solid coat and a body-aligned masked coat on one rigged cat without modifying the rig.

For each pilot, record what was authored and what actually worked in the target viewer/game, including which controls remain unsupported. Keep ordinary assets without customization working unchanged.
