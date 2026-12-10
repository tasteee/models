# Complete 3D Asset Production Agent Kit

For published library timestamps and the viewer sort, see [Model date added](model-date-added.md). Do not set a model's added date from an edit or rebuild.

For this GitHub repo, follow the [model-set publishing checklist](publishing-model-sets.md) after producing and validating assets. It specifies the flat GitHub layout and how to publish and verify a complete collection.

## Start here — instructions for the agent

This document bundles all eight original text files. The only separate input is [`art-direction.png`](art-direction.png), the visual quality reference. Read this document and inspect that image before producing any asset. The user’s individual model request is the asset brief.

**One model per shape, not per finish.** When only color, paint, print, texture or surface finish changes, make one editable source and one primary GLB with stable named material slots and a sensible default. Add the other looks as material presets on that asset, not duplicate models. See §25 for authoring, metadata and validation.

If a writable workspace is available, reconstruct the eight files below side by side in the project root, using their exact filenames and the contents inside each outer fenced block (do not include the outer fence). Preserve inner Markdown fences. Copy the image alongside them and create `assets/` if missing. Do not overwrite an existing library or newer standards without reconciling them. Treat the original AGENTS.md setup instructions as applying to these reconstructed files, not to separate uploads. Install dependencies from requirements.txt if needed and permitted. Run the included validation and indexing scripts as instructed. If you cannot reconstruct files or run tools, still follow the standards where possible and explicitly report limitations; do not claim executable validation was performed.

The JSON Schema is the machine-readable metadata contract, the taxonomy is the classification registry, and the armchair metadata is illustrative only. Keep the existing asset catalog available to check library-wide uniqueness.

## Bundled files

### File: `AGENTS.md`

```markdown
# Flat-upload setup

All companion files are provided side by side as attachments. Read them by filename, not by their original folder paths. If you have a writable workspace, copy the supplied files into one project root without changing their contents; create an `assets/` directory for outputs. The supplied scripts are adapted to run from that root. If attachments cannot be copied or tools cannot run, report the limitation and do not claim validation. Treat the attached example as illustrative only, not an existing asset. If an existing library is unavailable, global uniqueness and taxonomy compatibility with it cannot be verified; retain the canonical taxonomy and library index across sessions when possible.

# Asset production agent instructions

Before creating or revising any model, read:
- `asset-production-standard.md` — complete art and technical direction.
- `asset.schema.json` — authoritative metadata structure.
- `taxonomy.json` — shared search vocabulary.
- `art-direction.png` — visual quality benchmark, not a mandatory palette.

Treat the user's individual model request as the asset brief. Produce an actual editable 3D model and export a self-contained GLB using available modeling tools (such as Blender). A rendered image alone is not a model. If tools are unavailable, report the limitation rather than claiming delivery.

**One model per shape, not per finish.** When only color, paint, print, texture or surface finish changes, make one editable source and one primary GLB with stable named material slots and a sensible default. Add the other looks as material presets on that asset, not duplicate models. See §25 for authoring, metadata and validation.

Create `assets/<slug>/model.glb`, `metadata.json`, `thumbnail.webp`, and applicable source, collision, LOD and supporting files. Preserve existing IDs across revisions. Keep the existing library intact. Add optional metadata whenever applicable, especially spatial zones, pivots, attachments, functional parts and interaction points. Do not omit a known useful capability just because it is optional in the schema.

Use actual measured exported bounds and statistics. For geometry counts use the sum across unique glTF mesh primitives (vertex accessor counts per primitive, including repeated accessor references), not the sum of scene instances. Record default-pose scene bounds in asset-root coordinates. For skinned, animated, compressed or unusual geometry, inspect with a compatible tool and report measurement limitations.

Check the central taxonomy and all existing IDs/names/slugs. Add genuinely new vocabulary centrally as needed; do not create synonyms as competing classifications. Increment taxonomy version for changes and migrate existing metadata version references after compatibility checks. If a new primary category is added, update the schema category enum too. Do not alter schema contracts casually; document and migrate breaking changes.

Run `python validate.py assets` and fix failures. Inspect rendered model from multiple angles and verify visual quality, origin, placement, functional parts, collision and animation manually where relevant. Automated checks are not sufficient for art approval or full runtime validation. Report any skipped checks. Run `python build_index.py` after successful validation.

The schema is the machine-readable contract; the production standard supplies artistic and behavioral intent. If the current schema cannot express a needed optional detail, use a documented extension or propose a schema change rather than silently dropping it.

Deliver the package paths and a concise report of dimensions, triangles, included capabilities, and any limitations. Never claim an unperformed validation or uncreated artifact exists.
```

### File: `asset-production-standard.md`

````markdown
# Stylized Mid-Poly 3D Asset Production Standard

## 1. Objective

Produce premium stylized mid-poly 3D assets for a large, cohesive, searchable, interactive world-building library. The library is intended to contain 10,000 or more assets that users can independently select, customize and place within their own 3D environments.

Every asset must:

- Belong to the same consistent visual world.
- Maintain believable real-world proportions.
- Be independently placeable and reusable.
- Support predictable placement and transformation.
- Include comprehensive, machine-readable metadata.
- Be optimized for real-time rendering.
- Support future world-building features without requiring unnecessary modifications to existing assets.

The reference aesthetic is premium stylized realism: handcrafted, tactile, sophisticated, dimensional and semi-realistic.

## 2. Visual Art Direction

- Premium stylized mid-poly, semi-realistic proportions and handcrafted environmental assets.
- Softened geometric construction, believable material representation and refined silhouettes.
- Subtle artistic simplification and natural visual character.
- Sophisticated rather than cartoonish.

The visual quality should sit comfortably between traditional low-poly game art and realistic 3D rendering. Assets should feel intentionally designed rather than assembled from basic geometric primitives.

The aesthetic must remain applicable across residential, commercial, industrial, natural, historical, contemporary and other environments. Do not confuse a particular environment's color palette, lighting or decorative style with the shared modeling aesthetic.

## 3. Geometry and Silhouette

### General construction

- Maintain believable real-world proportions and clean, intentional topology.
- Prioritize recognizable, refined silhouettes.
- Model meaningful structural details, including seams, joints, trim, handles, fasteners and construction details.
- Preserve natural curvature and object thickness. Avoid paper-thin surfaces where thickness would naturally exist.

### Edge treatment

- Apply deliberate bevels to exposed edges, with multiple segments where appropriate.
- Scale bevel widths proportionally to the object.
- Avoid unnecessarily sharp 90-degree edges; preserve genuinely sharp edges where functionally or materially appropriate.
- Ensure edges respond naturally to lighting.

### Curvature and shading

- Use sufficient geometry for convincing curves and smooth shading on appropriate curved surfaces.
- Use weighted normals where beneficial; preserve hard normals at intentional structural edges.
- Avoid visible triangulation across smooth surfaces and unnecessarily faceted cylindrical objects.
- Allow subtle faceting only where it supports the aesthetic.

Organic objects and upholstered furniture should not appear to be constructed from angular blocks. Do not apply flat shading indiscriminately. The polygonal nature of an object should be understated, not its defining visual characteristic.

## 4. Geometry Budgets

Use the following triangle ranges as flexible production targets for the primary model, excluding optional LODs and separate collision meshes.

| Asset category | Triangle range |
|---|---:|
| Simple architectural pieces | 24–375 |
| Small props | 200–750 |
| Decorative accessories | 600–1,250 |
| Lighting fixtures | 800–1,875 |
| Tables and cabinets | 1,000–2,500 |
| Upholstered furniture | 3,000–6,250 |
| Small vegetation | 1,000–1,875 |
| Large vegetation | 3,000–6,250 |
| Complex furniture | 4,000–7,500 |
| Small appliances | 1,000–3,000 |
| Large appliances | 2,000–6,000 |
| Plushies and soft objects | 1,500–4,000 |
| Bicycles and motorcycles | 5,000–15,000 |
| Passenger vehicles | 8,000–25,000 |
| Complex machinery | 5,000–25,000 |
| Modular building sections | 500–5,000 |
| Complete buildings | 5,000–30,000 |

These are targets, not mandatory minimums or hard limits. Use additional geometry whenever it meaningfully improves silhouette quality, surface curvature, edge treatment, material representation, structural accuracy, animation deformation or close-range appearance.

Never add geometry solely to satisfy a triangle target. Prioritize visible quality over arbitrary polygon counts. Avoid aggressive simplification that produces noticeably angular curves, blocky upholstery or primitive-looking organic forms.

## 5. Materials and Textures

Use physically based materials compatible with glTF 2.0.

- Rich, restrained colors; subtle tonal variation; material-appropriate roughness; controlled reflectivity; convincing surface characteristics; consistent texture density; restrained surface imperfections.
- Avoid excessive texture noise, photographic detail, unnecessary weathering and generic plastic-like finishes.

| Material | Direction |
|---|---|
| Wood | Subtle directional grain, natural tonal variation, convincing joints, softened exposed edges, appropriate varnish and finish. |
| Fabric | Convincing thickness and softness, natural folds and compression, subtle seams and stitching, restrained texture, rounded upholstery. |
| Leather | Softly rounded edges, subtle creases and compression, appropriate seams and stitching, satin or matte finish. |
| Metal | Correct metallic properties, appropriate roughness, controlled reflections, convincing thickness and construction. |
| Ceramic | Refined curved silhouettes, slight surface variation, appropriate glazed or matte finish, convincing wall thickness. |
| Glass | Appropriate transparency or transmission, convincing thickness, controlled reflectivity, renderer compatibility. |
| Plastic | Appropriate roughness, subtle molding details, convincing curvature; avoid uniformly glossy toy-like finishes unless intended. |
| Stone and concrete | Simplified natural variation, appropriate weight and thickness, restrained detail; avoid exaggerated procedural noise. |

## 6. Organic Assets

- Use individually shaped leaves and petals with sufficient geometry for natural curvature.
- Introduce variation in scale, orientation and shape.
- Avoid excessively angular foliage and overly symmetrical branch arrangements.
- Maintain believable growth patterns and appropriate branch and trunk thickness.
- Represent seasonal conditions where applicable.

Organic assets should feel alive and naturally formed, rather than assembled from repeated geometric primitives. Support optional seasonal variants, growth stages and wind animation where appropriate.

## 7. Texture and Material Standards

Prefer efficient, reusable PBR materials. Supported texture types include base color, normal, roughness, metallic, ambient occlusion, emissive and opacity when required. Follow glTF texture channel and color-space conventions.

| Asset type | Suggested texture resolution |
|---|---|
| Small props | 256–512 |
| Medium props | 512–1024 |
| Furniture | 512–1024 |
| Large objects | 1024–2048 |
| Complex vehicles | 1024–2048 |
| Major structures | 1024–2048 |

Use higher resolutions only when visibly justified. Use reusable materials where practical, minimize unnecessary material slots, maintain consistent perceived texel density, avoid redundant files, and use intentional UV layouts. Textures must not depend on external file paths. Do not bake directional lighting or environmental shadows into materials. Support recoloring through designated material slots where appropriate.

## 8. Real-World Scale

Every asset must be authored at believable real-world scale, in meters, with width, height and depth. Actual exported geometry must match its declared dimensions within reasonable measurement tolerance. A lawn chair placed beside a pickup truck must exhibit the same relative scale as in reality.

- Never normalize assets to an arbitrary unit cube or use thumbnail framing to determine model scale.
- Apply scale transforms where appropriate and preserve correct relative proportions.
- Measure dimensions from the exported model.
- Include optional nominal dimensions when an asset has a meaningful standardized construction size.
- For movable parts, measure the default resting configuration and document alternate bounds when relevant.

## 9. Coordinate System

Use a consistent right-handed coordinate system for exported GLB files:

- X represents width; Y represents height; Z represents depth.
- Positive Y is up; positive Z is forward.
- Measurements use meters.
- Metadata rotations use quaternion arrays ordered `[x, y, z, w]`.
- Position vectors use `[x, y, z]`.

Document exceptional orientation requirements and convert modeling application coordinates into the standard exported coordinate system.

## 10. Origins and Pivots

Every model must have an intentional root origin supporting predictable placement.

| Asset type | Default origin convention |
|---|---|
| Furniture and ground props | Bottom center |
| Vegetation | Base of trunk or stem |
| Vehicles | Ground-level center |
| Wall objects | Rear mounting center |
| Ceiling objects | Upper attachment point |
| Hanging objects | Suspension point |
| Doors | Hinge pivot |
| Drawers | Defined sliding origin |
| Modular pieces | Designated snap origin |
| Handheld objects | Appropriate grip point |

Movable components must have independent pivots aligned with actual movement. Do not flatten meaningful movable components into a single static mesh.

## 11. Asset Classification

Every asset must include a globally unique UUID, unique descriptive name, unique lowercase kebab-case slug, natural-language description, primary category, one or more subcategories, relevant search tags, search aliases, dominant materials and colors, and compatible environments.

Use a centrally maintained taxonomy. Do not introduce competing synonymous categories such as plants, plant-life, greenery and vegetation.

Suggested primary categories: architecture, furniture, vegetation, vehicles, electronics, appliances, lighting, decoration, textiles, kitchenware, food-and-drink, tools, machinery, containers, clothing, toys, signage, infrastructure, terrain, natural-objects, animals, sports-and-recreation, personal-items, office-supplies, building-materials, miscellaneous. Extend through the central registry.

Tags should describe meaningful characteristics: function, material, shape, construction, condition, season, historical period, architectural style, decorative style, environmental context, size classification and distinguishing features. Example tree tags: pine, evergreen, snowy, winter, alpine, mature, dense-foliage. Avoid generic or irrelevant tags.

Aliases should include legitimate alternative names and synonyms, such as sofa/couch, refrigerator/fridge, automobile/car and nightstand/bedside table, without creating duplicate taxonomy categories.

## 12. Environment and Context Metadata

Describe environments where the asset could reasonably appear: indoor, outdoor, sheltered outdoor and underwater. Optional classifications include room types, building types, biomes, geographic regions, architectural styles, historical periods, seasons, weather conditions, asset condition and typical use cases.

This information supports manual search and future procedural generation. Do not invent geographic, historical or cultural specificity when it is not established.

## 13. Placement Rules

Describe compatible placement surfaces: ground, floor, wall, ceiling, tabletop, shelf, water-surface, underwater, terrain, attachment-point and free-space.

Include appropriate behavior: default orientation, surface normal alignment, rotation and scaling constraints, uniform or non-uniform scaling, suggested scaling limits, grid snapping compatibility and preferred increment, support requirements, stacking, terrain and object intersection, free floating and minimum placement clearance where applicable.

Placement rules describe sensible defaults rather than unnecessarily restricting creative freedom.

## 14. Bounds and Spatial Metadata

Every asset must include measured local-space axis-aligned bounding-box minimum, maximum, center and physical dimensions.

Support optional oriented bounding boxes, occupancy footprints, ground contact polygons, placement/movement/interaction clearance volumes, walkable surfaces and alternate configuration bounds.

Distinguish visual bounds from collision bounds and placement occupancy. A tree canopy may extend over a path without its trunk blocking the path. A door clearance volume represents the space required to open it.

## 15. Snap Points

When applicable, include precise snap points for modular walls, floors, roofs, fences, countertops, cabinets, shelving, pipes, roads, stairs and railings.

Each point should define a unique local identifier, local-space position and rotation, connection type, compatible types, optional connector gender, alignment tolerance, compatible asset identifiers and connector dimensions. Snap points must correspond to actual geometry; do not approximate visually when precise measurements can be obtained.

## 16. Attachment Points

Support attachment points for mounted or equipped objects: vehicle accessories, lighting, cabinet handles, wall decorations, wheels, detachable furniture, equipment and handheld items.

Each point may define an identifier, purpose, local position and rotation, compatible attachment types, associated model node and optional maximum load. Attachment points must remain aligned when the asset is transformed.

## 17. Surface Zones

Identify usable surfaces on desktops, tables, shelves, countertops, window sills, cabinet tops, seats, display stands and trays.

Each zone may include an identifier, surface type, local position and rotation, normal, boundary polygon or dimensions, usable area, vertical clearance, supported object categories and maximum supported weight.

A bookshelf should expose its individual shelves; a table should expose its usable tabletop. Exclude obstructions and areas that cannot reasonably support objects.

## 18. Interaction Points

Support interactions such as sitting, lying down, opening doors and drawers, operating switches, using computers, driving, turning faucets, picking up objects, climbing ladders and opening containers.

Each point may define an identifier, type, local position and rotation, character approach position, required clearance, associated model node, animation and state, and required capabilities or conditions. Describe capabilities independently of gameplay implementation.

## 19. Functional Parts and Articulation

Preserve movable parts as named nodes: doors, drawers, cabinet doors, wheels, steering assemblies, fan blades, switches, levers, handles, clock hands, gauge needles, hinged lids and adjustable furniture components.

Optional articulation metadata includes part identifier, node name, parent part, joint type, pivot position, axis, minimum and maximum movement, default position, movement unit and continuous movement. Joint types: fixed, revolute, prismatic, continuous. Use radians for angular limits and meters for linear limits. Pivots and local transforms must be correct.

## 20. Animation Support

Include animations in GLB or referenced companion assets when applicable: open, close, rotate, oscillate, fold, unfold, idle, wind, power on/off and mechanical operation.

Metadata may include identifier, clip name, duration in seconds, loop behavior, default playback speed, associated interaction, affected nodes, starting and resulting states, and transition relationships. Do not report animations not actually supplied.

## 21. Asset States

Support descriptive states such as open/closed, on/off, extended/retracted, active/inactive, empty/full, running/stopped, healthy/dead. States may reference node transforms, visibility, material changes, clips, alternate meshes, emissive behavior and transitions. Asset metadata describes available states; the world instance determines current state.

## 22. Collision

Every asset must define recommended collision behavior. Types: none, box, sphere, capsule, cylinder, convex-hull, compound, mesh, custom.

Prefer simple collision shapes when sufficient and separate collision geometry for complex assets. Metadata may include type, dimensions, local offset and rotation, solidity, trigger behavior, collision mesh reference, compound colliders and collision groups. Do not default to detailed render meshes for complex movable objects or obstruct usable surfaces/openings unnecessarily.

## 23. Physics Metadata

Optional suggested properties: body type (static, dynamic, kinematic), mass in kilograms, center of mass, friction, restitution, linear and angular damping, gravity behavior, buoyancy, mobility, pickup compatibility and stacking. These are recommended defaults, not scientifically measured values unless measured. Use null for unknown properties.

## 24. Materials and Customization

Support upholstery recoloring, wood finishes, metal finishes, vehicle paint, curtain patterns, decorative textures and lighting color.

Each customizable slot may define an identifier, associated material name, label, supported properties, default values, allowed values/ranges and texture replacements. Properties may include base color, roughness, metallic, emissive color/intensity and texture selection. Preserve meaningful material separation; do not merge independently customizable surfaces into inseparable textures unless necessary.

## 25. Variants and Collections

Support color, material, seasonal, condition, size and growth-stage variants, furniture collections, modular kits and product families.

Metadata may include collection, family and variant group identifiers, parent asset, variant characteristics, related assets, shared materials and shared geometry references. Use material variants when only material changes. Use separate asset records when geometry, dimensions or capabilities differ meaningfully. Every independently cataloged asset must have a permanent UUID.

### Reusable finishes are the default

For multi-zone customization, placed graphics, interchangeable parts and live surfaces, follow [the asset customization specification](asset-customization.md).

- **Tint** a named material for solid color changes. Red and blue paint can share the same maps; preserve metalness, roughness and clearcoat where appropriate. Do not make a texture just to change a flat color.
- **Swap a material or texture** for a different surface or print (e.g. cotton vs. satin, stripes vs. polka dots). Use tileable patterns at a consistent physical scale and reuse them across compatible assets. Use UV-mapped artwork or a decal for a placed graphic or livery. Do not bake colors or prints into mesh geometry.
- **Isolate what changes.** Use stable, descriptive material slot names (e.g. `body_paint` or `shirt_fabric`); keep glass, trim, tires, decals and other independent surfaces separate. Do not tint the entire scene by default. Include one finished default appearance that works without variant support.
- **Use the existing metadata contract.** Give each preset a stable `variants[].id` under the base asset's UUID. Use `attributes` for descriptive information and `material_overrides` for named-slot settings understood by the target app. Register any referenced external textures as dependencies and publish them. For a small set of bundled looks, optional glTF `KHR_materials_variants` is supported by the format; use it only after checking the target importer and keep a fallback. Do not count the same named look twice if it is represented in both metadata and the GLB.
- **Only change geometry when the form or fit changes.** A new car body, shirt cut, actual ripped opening, or a different worn/hung drape needs authored geometry, whether as a mesh option or a separate asset. A colorway, print, or surface wear without a change in shape does not. Preserve old models, IDs and URLs until an explicit migration is approved; verify that candidates really share geometry, UVs, and functional setup before treating them as duplicates.
- **Verify exported behavior.** Re-open the GLB, verify the default and intended material targets, and check that all textures resolve. If the target app supports switching, test both tint and a texture swap (when applicable), default reset, and two instances with different looks without changing the mesh or recoloring each other. Report authoring/export checks separately from app support; publishing files alone does not enable a finish picker.

## 26. Procedural Generation Metadata

Support contextual and spatial compatibility: nightstands beside beds, mugs on tables, chairs near desks, pine trees in forests and refrigerators in kitchens.

Optional fields: typical locations, surrounding categories, compatible surface types, companion assets, minimum/preferred spacing, orientation relationships, distribution patterns, clustering, repetition suitability, rarity, randomization constraints and seasonal availability. Do not hard-code scenes or assign arbitrary rarity/distribution values without a meaningful basis.

## 27. Navigation and Accessibility

Support optional navigation blocking, walkability, climbability, walkable surfaces, navigation exclusion volumes, traversable openings, doorway dimensions, stair geometry, character clearance and navigation connection points.

A rug should not block navigation; a wall should; stairs should expose a traversable route; trees should block movement around the trunk rather than necessarily the entire canopy. Keep metadata independent of the navigation engine.

## 28. Levels of Detail

Support optional distance-based LODs where beneficial.

| Level | Relative triangle count |
|---|---:|
| LOD0 | 100% |
| LOD1 | 50–70% |
| LOD2 | 20–35% |
| LOD3 | 5–15% |

Preserve silhouette, dimensions, origin, material appearance and attachment alignment. Avoid noticeable popping where practical. Remove insignificant details before important structural geometry. Small inexpensive assets may not require LODs. Record measured triangle counts for supplied LODs. Support optional distant vegetation impostors.

## 29. Rendering and Performance

Minimize unnecessary draw calls, material slots, duplicate/unused geometry, transparency and texture memory. Support instancing and reusable materials/geometry where appropriate. Preserve important visual detail and avoid destructive optimization.

Record triangle, vertex, mesh, primitive, material and texture counts, file size in bytes, transparency usage, animation and skinning presence, and required glTF extensions. Identify batching/instancing suitability when applicable. Do not report unmeasured performance statistics.

### Optimize pass before publishing

Run this glTF-Transform pass on every exported GLB as the last step before you measure statistics, write metadata and publish. It changes neither the look nor the parts of a model: it shares duplicate geometry, merges identical vertices, drops unused data, reorders triangles for the GPU and stores UVs as 16-bit values. On the vehicle collections it cut main GLB size by about 18%.

```bash
gt="npx -y -p @gltf-transform/cli@4.5.1 gltf-transform"
$gt dedup  in.glb out.glb --materials false --textures false
$gt weld   out.glb out.glb
$gt prune  out.glb out.glb --keep-attributes true --keep-leaves true --keep-indices true
$gt reorder out.glb out.glb
$gt quantize out.glb out.glb --pattern "TEXCOORD_*" --quantize-texcoord 14
```

For LODs, simplify the exported LOD0, then run the same five commands on each result. These settings land in the §28 ranges for most models:

```bash
$gt simplify in.glb lod1.glb --ratio 0.6  --error 0.002 --lock-border false
$gt simplify in.glb lod2.glb --ratio 0.27 --error 0.03  --lock-border false
```

Why these flags:

- `--materials false` on dedup keeps every material and its name, even when two share a color. Code finds slots like `paint` by name.
- `--keep-attributes true` on prune keeps UVs on untextured materials. Without it, prune deletes the UVs that runtime patterns and masks need.
- `--keep-leaves true` keeps empty nodes used as attachment points, pivots and interaction points.
- Only UVs are quantized. Quantizing positions moves each node's origin, which breaks wheel, door, ladder and boom pivots. Quantized normals need `KHR_mesh_quantization`, which this CLI does not declare, so the file would be invalid.
- No `optimize`, `meshopt`, `draco` or `palette`. `optimize` flattens and joins the node tree, and `palette` merges materials. The `validate.py` in this kit reads GLBs with trimesh, which cannot read meshopt or Draco geometry.

Check the result before publishing:

- `$gt validate out.glb` reports no errors. Degenerate-triangle warnings from the source model are fine.
- Every node, material and UV set from the source is still present, with the same node transforms.
- `validate.py` passes on the re-measured package. Drawn triangles stay the same, but measured counts can drop when identical meshes are shared.
- Render or open the model next to the source in a three.js-based viewer, such as this repo's viewer, and confirm it looks the same.

## 30. Lighting Metadata

For lamps, streetlights, candles, televisions, neon signs, vehicle headlights and flashlights, support optional light identifier, node, type, local position/rotation, color, color temperature, intensity and unit, range, spot cone angles, default enabled state, shadow behavior and associated emissive material.

Use explicit units appropriate to light type. Distinguish emissive appearance from actual illumination. Do not bake environmental lighting into models.

## 31. Audio Metadata

Support optional audio capabilities for clocks, fans, vehicles, water, doors and machinery. Fields may include emitter position, event identifier, associated interaction or animation, looping, suggested volume and audible range, and referenced audio file. Do not invent audio files or claim they are supplied when only a capability is described.

## 32. Thumbnail and Preview Standards

Every asset must include a WebP thumbnail, recommended 512 × 512 pixels, transparent or standardized neutral background, consistent soft studio lighting, subtle ambient occlusion, clear material definition, appropriate three-quarter angle, entire asset visible, consistent framing/padding, no labels, watermarks or unrelated objects.

Optional front, side, rear, top, detail, wireframe and turntable previews. Thumbnail framing must not alter actual model scale. Previews are not authoritative geometry representations.

## 33. Asset Identity and Versioning

Require permanent UUID, unique descriptive name, unique stable slug, asset revision, metadata schema version, taxonomy version and visual style version.

Preserve UUIDs across revisions and renaming; never reuse unrelated identifiers. Optional creation/modification timestamps, previous revision, deprecation status, replacement identifier, change notes and content hashes. Names may evolve; permanent identifiers must remain stable.

## 34. Provenance and Licensing

Record known creator, creation method, source URL, source asset identifier, original source file, license identifier/URL, attribution requirements, commercial use, modification, redistribution, derivative work permissions, third-party dependencies and reference information.

Do not invent licensing or ownership information. Use null for unknown information. Unknown redistribution rights must not be treated as approval for public redistribution.

## 35. File and Directory Structure

Every asset must have its own directory named using its unique slug.

```text
vintage-leather-armchair/
├── model.glb
├── metadata.json
├── thumbnail.webp
├── collision.glb
├── lod/
│   ├── lod-1.glb
│   └── lod-2.glb
├── previews/
│   ├── front.webp
│   ├── side.webp
│   └── detail.webp
├── source/
│   └── model.blend
└── LICENSE.txt
```

Required: model.glb, metadata.json, thumbnail.webp. Optional: collision models, LODs, previews, animation, audio, editable source, license documentation, variant geometry and supporting files.

All references must use relative paths within the asset directory. The primary GLB must be self-contained with all required rendering materials and textures. Preserve editable source files whenever available.

## 36. Required JSON Metadata

Every asset must include valid `metadata.json`. The following record is illustrative. Determine values independently for every asset.

```json
{
  "schema_version": 1,
  "taxonomy_version": 1,
  "version": 1,
  "id": "5b89cf08-a079-46bb-8373-753332e63143",
  "name": "Vintage Cognac Leather Armchair",
  "slug": "vintage-cognac-leather-armchair",
  "description": "A substantial vintage leather reading chair with wide upholstered armrests and short walnut feet.",
  "category": "furniture",
  "subcategories": ["seating", "armchairs"],
  "tags": ["vintage", "leather", "upholstered", "cognac", "reading-chair", "wide-armrests"],
  "aliases": ["easy chair", "lounge chair", "reading chair"],
  "style": {"id": "stylized-mid-poly", "version": 1},
  "dimensions": {"unit": "meters", "width": 0.92, "height": 0.88, "depth": 0.95},
  "bounds": {"min": [-0.46, 0, -0.475], "max": [0.46, 0.88, 0.475], "center": [0, 0.44, 0]},
  "coordinate_system": {"handedness": "right", "up_axis": "+Y", "forward_axis": "+Z", "unit": "meters"},
  "origin": {"type": "bottom-center"},
  "materials": ["leather", "wood"],
  "colors": ["cognac-brown", "dark-brown"],
  "environment": ["indoor"],
  "placement": {
    "surfaces": ["floor"],
    "align_to_normal": false,
    "allow_rotation": true,
    "rotation_axes": ["y"],
    "allow_scaling": true,
    "uniform_scaling_only": true,
    "requires_support": true,
    "stackable": false,
    "allow_intersection": false
  },
  "collision": {"type": "compound", "is_solid": true, "file": "collision.glb"},
  "geometry": {
    "triangle_count": 5200,
    "vertex_count": 3400,
    "mesh_count": 4,
    "primitive_count": 4,
    "material_count": 2,
    "texture_count": 4,
    "file_size_bytes": 850000,
    "has_animations": false,
    "has_skinning": false,
    "uses_transparency": false,
    "required_extensions": []
  },
  "files": {"model": "model.glb", "thumbnail": "thumbnail.webp", "collision": "collision.glb", "source": "source/model.blend"},
  "license": {"identifier": null, "commercial_use": null, "modification": null, "redistribution": null, "attribution_required": null}
}
```

The example values are illustrative and must not be copied as measured model statistics.

## 37. Optional JSON Metadata

The shared schema must support these properties. Include applicable properties; examples are not universal defaults.

```json
{
  "context": {"room_types": [], "building_types": [], "biomes": [], "regions": [], "periods": [], "seasons": [], "weather_conditions": [], "condition": null},
  "nominal_dimensions": null,
  "footprint": {"polygon": [], "area_m2": null},
  "clearance_volumes": [],
  "alternate_bounds": [],
  "snap_points": [],
  "attachment_points": [],
  "surface_zones": [],
  "interaction_points": [],
  "parts": [],
  "joints": [],
  "animations": [],
  "states": [],
  "material_slots": [],
  "customization": {"supports_recoloring": null, "supports_material_replacement": null, "supports_texture_replacement": null},
  "relationships": {"family_id": null, "collection_ids": [], "variant_group_id": null, "parent_asset_id": null, "related_asset_ids": []},
  "variant_attributes": {},
  "variants": [],
  "dependencies": [],
  "physics": {"body_type": "static", "mass_kg": null, "center_of_mass": null, "friction": null, "restitution": null, "linear_damping": null, "angular_damping": null, "movable": null, "pickup_compatible": null},
  "navigation": {"blocks_navigation": null, "walkable": null, "climbable": null, "walkable_surfaces": [], "connections": [], "exclusion_volumes": []},
  "procedural": {"typical_locations": [], "companion_categories": [], "companion_asset_ids": [], "minimum_spacing_m": null, "preferred_spacing_m": null, "distribution": null, "clustering": null, "rarity": null, "randomization": null},
  "lods": [],
  "lights": [],
  "audio_emitters": [],
  "performance": {"instancing_compatible": null, "batching_compatible": null},
  "provenance": {"creator": null, "creation_method": null, "source_url": null, "source_asset_id": null, "references": []},
  "timestamps": {"created_at": null, "updated_at": null},
  "revision": {"previous_version": null, "deprecated": false, "replacement_asset_id": null, "change_notes": []},
  "content_hashes": {}
}
```

Omit irrelevant optional metadata. Use empty arrays when a supported collection is known to contain no entries, and null when a relevant value is unknown. Do not confuse missing information with a verified negative capability.

## 38. Optional Spatial Record Examples

### Snap point

```json
{"id": "right-edge", "type": "wall-edge", "position": [1.5, 0, 0], "rotation": [0, 0, 0, 1], "compatible_types": ["wall-edge"], "tolerance_m": 0.005}
```

### Surface zone

```json
{"id": "tabletop", "type": "horizontal-support", "position": [0, 0.75, 0], "rotation": [0, 0, 0, 1], "normal": [0, 1, 0], "shape": "rectangle", "dimensions": {"width": 1.2, "depth": 0.65}, "clearance_height_m": null, "supported_categories": []}
```

### Attachment point

```json
{"id": "front-wheel-mount", "type": "wheel-mount", "position": [0, 0.32, 0.95], "rotation": [0, 0, 0, 1], "node": "FrontWheelMount", "compatible_types": ["motorcycle-wheel"]}
```

### Interaction point

```json
{"id": "sit", "type": "sit", "position": [0, 0.46, 0], "rotation": [0, 0, 0, 1], "approach_position": [0, 0, 0.85], "node": null, "animation_id": null}
```

### Articulated joint

```json
{"id": "front-wheel-rotation", "node": "FrontWheel", "type": "continuous", "axis": [1, 0, 0], "unit": "radians", "minimum": null, "maximum": null, "default": 0}
```

### Customizable material slot

```json
{"id": "upholstery", "material": "LeatherUpholstery", "label": "Upholstery", "properties": ["base_color", "roughness"]}
```

### LOD record

```json
{"level": 1, "file": "lod/lod-1.glb", "triangle_count": 3100, "screen_coverage_threshold": 0.15}
```

All spatial values must correspond to the actual exported model and coordinate system. Referenced node names must exist in the model.

## 39. Metadata Schema and Validation

Maintain a centralized JSON Schema using Draft 2020-12 or an explicitly documented compatible version. Define required/optional properties, types, enumerations, numeric ranges, arrays, identifier formats, vectors, rotations, conditional requirements, schema version and extension conventions.

Use snake_case properties and lowercase kebab-case taxonomy identifiers/slugs. Do not add arbitrary top-level fields; use a documented extensions namespace for experimental/application-specific fields. Maintain backward compatibility where practical and explicit migrations for breaking changes.

Validate cross-asset UUID uniqueness and taxonomy references against the registry. Validate file existence, node references, geometry statistics and spatial measurements programmatically. JSON Schema alone cannot validate geometry or external files.

## 40. Model Inspection and Quality Assurance

Before delivery verify:

- Geometry: real-world dimensions, refined silhouette, curvature, bevels, normals/shading; no unintended duplicate/internal/disconnected or degenerate geometry, holes, intersections or z-fighting. Intentional open surfaces and separate components are permitted.
- Materials: correct assignments, UVs, complete textures, PBR properties; no unresolved references, unintended transparency or baked environmental lighting.
- Spatial behavior: origin, orientation, scale, bounds, collision, surface zones, snap and attachment points, functional pivots.
- Metadata: valid JSON, schema compliance, UUID, unique name/slug, approved taxonomy, tags, geometry statistics, relative paths and node references; no fabricated measurements or licensing.
- Presentation: visual direction, complete thumbnail, appearance under neutral lighting, cohesion with existing assets.
- Runtime: valid glTF 2.0, successful load in compatible renderer, no missing dependencies or unsupported required extensions, correct supplied animations/articulation.

Do not mark assets as validated unless checks were performed. Report failed, skipped and unavailable checks.

## 41. Library Architecture

Separate immutable asset definitions from individual world instances. Asset metadata describes what an asset is; instance data describes how it is used.

Instance data may store unique instance ID, asset UUID/version, world position/rotation/scale, material overrides, selected variant, animation/interaction state, parent instance, attachment relationships and user properties. Do not duplicate geometry or full metadata merely because an asset appears multiple times.

Generate a central index from individual records supporting full-text search, category/subcategory/tag/material/color/dimension/environment/capability filtering, collection browsing, variant discovery and relationships. Individual metadata files remain authoritative; the index is rebuildable derived data.

## 42. Information Integrity

Never fabricate geometry statistics, bounds, file sizes, capabilities, animations, material slots, node names, licensing, attribution, validation or file references.

Distinguish measured, authored, recommended, estimated and unknown values. Proposed real-world dimensions and physical properties may be recommendations; exported dimensions and geometry statistics must be measured. Omit irrelevant optional capabilities; use null for relevant unknown values where allowed.

## 43. Prohibited Visual Characteristics

Avoid voxel construction, blocky silhouettes, angular organic shapes, indiscriminate flat shading, harsh geometric simplification, generic primitive construction, unnecessary sharp edges, exaggerated cartoon proportions, toy-like rounding, inappropriate plastic finishes, photorealistic microdetail, excessive weathering, oversaturation, texture noise, inconsistent scale, arbitrary orientation and unnecessary geometry complexity.

The intended aesthetic is refined, softened, handcrafted stylized realism.

## 44. Final Delivery Requirements

1. Determine intended real-world dimensions.
2. Determine category and classification.
3. Produce the model using the established art direction.
4. Establish scale, orientation and origin.
5. Create appropriate materials and textures.
6. Preserve functional parts and pivots.
7. Identify applicable optional capabilities.
8. Author spatial and interaction metadata.
9. Export a self-contained GLB.
10. Measure actual exported geometry statistics.
11. Generate standardized thumbnail.
12. Generate metadata.json.
13. Produce relevant optional supporting files.
14. Validate geometry, metadata and file references.
15. Deliver complete asset directory.
16. Report limitations and incomplete capabilities.

Treat every asset as a permanent addition to a professional, extensible world-building ecosystem. Models must be visually consistent, technically reliable, searchable, scale-aware and prepared for reuse.

## 45. Individual Asset Request

Asset to produce:

[INSERT ASSET DESCRIPTION HERE]

Additional requirements:

[INSERT ASSET-SPECIFIC REQUIREMENTS HERE]

Visual reference:

[ATTACH ESTABLISHED ART DIRECTION REFERENCE]

Apply the complete production standard to the requested asset. Preserve shared art direction while respecting the object's individual identity, functionality, materials and real-world construction.
````

### File: `asset.schema.json`

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "World asset metadata v1",
  "type": "object",
  "properties": {
    "date_added": {
      "type": "string",
      "format": "date-time",
      "description": "Optional published UTC date derived from the primary model history."
    },
    "schema_version": {
      "const": 1
    },
    "taxonomy_version": {
      "type": "integer",
      "minimum": 1
    },
    "version": {
      "type": "integer",
      "minimum": 1
    },
    "id": {
      "type": "string",
      "format": "uuid"
    },
    "name": {
      "type": "string",
      "minLength": 1
    },
    "slug": {
      "type": "string",
      "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
    },
    "description": {
      "type": "string",
      "minLength": 1
    },
    "category": {
      "enum": [
        "architecture",
        "furniture",
        "vegetation",
        "vehicles",
        "electronics",
        "appliances",
        "lighting",
        "decoration",
        "textiles",
        "kitchenware",
        "food-and-drink",
        "tools",
        "machinery",
        "containers",
        "clothing",
        "toys",
        "signage",
        "infrastructure",
        "terrain",
        "natural-objects",
        "animals",
        "sports-and-recreation",
        "personal-items",
        "office-supplies",
        "building-materials",
        "miscellaneous"
      ]
    },
    "subcategories": {
      "type": "array",
      "items": {
        "type": "string",
        "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
      },
      "minItems": 1,
      "uniqueItems": true
    },
    "tags": {
      "type": "array",
      "items": {
        "type": "string",
        "pattern": "^(?:ChatGPT|[a-z0-9]+(?:-[a-z0-9]+)*)$"
      },
      "uniqueItems": true
    },
    "aliases": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1
      },
      "uniqueItems": true
    },
    "style": {
      "type": "object",
      "properties": {
        "id": {
          "const": "stylized-mid-poly"
        },
        "version": {
          "const": 1
        }
      },
      "required": [
        "id",
        "version"
      ],
      "additionalProperties": false
    },
    "dimensions": {
      "type": "object",
      "properties": {
        "unit": {
          "const": "meters"
        },
        "width": {
          "type": "number",
          "exclusiveMinimum": 0
        },
        "height": {
          "type": "number",
          "exclusiveMinimum": 0
        },
        "depth": {
          "type": "number",
          "exclusiveMinimum": 0
        }
      },
      "required": [
        "unit",
        "width",
        "height",
        "depth"
      ],
      "additionalProperties": false
    },
    "bounds": {
      "type": "object",
      "properties": {
        "min": {
          "type": "array",
          "items": {
            "type": "number"
          },
          "minItems": 3,
          "maxItems": 3
        },
        "max": {
          "type": "array",
          "items": {
            "type": "number"
          },
          "minItems": 3,
          "maxItems": 3
        },
        "center": {
          "type": "array",
          "items": {
            "type": "number"
          },
          "minItems": 3,
          "maxItems": 3
        }
      },
      "required": [
        "min",
        "max",
        "center"
      ],
      "additionalProperties": false
    },
    "coordinate_system": {
      "type": "object",
      "properties": {
        "handedness": {
          "const": "right"
        },
        "up_axis": {
          "const": "+Y"
        },
        "forward_axis": {
          "const": "+Z"
        },
        "unit": {
          "const": "meters"
        }
      },
      "required": [
        "handedness",
        "up_axis",
        "forward_axis",
        "unit"
      ],
      "additionalProperties": false
    },
    "origin": {
      "type": "object",
      "properties": {
        "type": {
          "type": "string",
          "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
        },
        "position": {
          "type": "array",
          "items": {
            "type": "number"
          },
          "minItems": 3,
          "maxItems": 3
        }
      },
      "required": [
        "type"
      ],
      "additionalProperties": false
    },
    "materials": {
      "type": "array",
      "items": {
        "type": "string",
        "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
      },
      "uniqueItems": true
    },
    "colors": {
      "type": "array",
      "items": {
        "type": "string",
        "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
      },
      "uniqueItems": true
    },
    "environment": {
      "type": "array",
      "items": {
        "enum": [
          "indoor",
          "outdoor",
          "sheltered-outdoor",
          "underwater"
        ]
      },
      "minItems": 1,
      "uniqueItems": true
    },
    "placement": {
      "type": "object",
      "properties": {
        "surfaces": {
          "type": "array",
          "items": {
            "enum": [
              "ground",
              "floor",
              "wall",
              "ceiling",
              "tabletop",
              "shelf",
              "water-surface",
              "underwater",
              "terrain",
              "attachment-point",
              "free-space"
            ]
          },
          "minItems": 1,
          "uniqueItems": true
        },
        "align_to_normal": {
          "type": "boolean"
        },
        "allow_rotation": {
          "type": "boolean"
        },
        "rotation_axes": {
          "type": "array",
          "items": {
            "enum": [
              "x",
              "y",
              "z"
            ]
          },
          "uniqueItems": true
        },
        "allow_scaling": {
          "type": "boolean"
        },
        "uniform_scaling_only": {
          "type": "boolean"
        },
        "requires_support": {
          "type": "boolean"
        },
        "stackable": {
          "type": "boolean"
        },
        "allow_intersection": {
          "type": "boolean"
        },
        "default_rotation": {
          "type": "array",
          "items": {
            "type": "number"
          },
          "minItems": 4,
          "maxItems": 4
        },
        "min_scale": {
          "type": "number",
          "exclusiveMinimum": 0
        },
        "max_scale": {
          "type": "number",
          "exclusiveMinimum": 0
        },
        "grid_increment_m": {
          "type": "number",
          "exclusiveMinimum": 0
        },
        "grid_snap": {
          "type": "boolean"
        },
        "allow_terrain_intersection": {
          "type": "boolean"
        },
        "free_floating": {
          "type": "boolean"
        },
        "minimum_clearance_m": {
          "type": "number",
          "minimum": 0
        }
      },
      "required": [
        "surfaces",
        "align_to_normal",
        "allow_rotation",
        "rotation_axes",
        "allow_scaling",
        "uniform_scaling_only",
        "requires_support",
        "stackable",
        "allow_intersection"
      ],
      "additionalProperties": false
    },
    "collision": {
      "type": "object",
      "properties": {
        "type": {
          "enum": [
            "none",
            "box",
            "sphere",
            "capsule",
            "cylinder",
            "convex-hull",
            "compound",
            "mesh",
            "custom"
          ]
        },
        "is_solid": {
          "type": "boolean"
        },
        "file": {
          "type": "string",
          "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
        },
        "dimensions": {
          "type": "array",
          "items": {
            "type": "number"
          },
          "minItems": 3,
          "maxItems": 3
        },
        "offset": {
          "type": "array",
          "items": {
            "type": "number"
          },
          "minItems": 3,
          "maxItems": 3
        },
        "rotation": {
          "type": "array",
          "items": {
            "type": "number"
          },
          "minItems": 4,
          "maxItems": 4
        },
        "is_trigger": {
          "type": "boolean"
        },
        "colliders": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "groups": {
          "type": "array",
          "items": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "uniqueItems": true
        }
      },
      "required": [
        "type",
        "is_solid"
      ],
      "additionalProperties": false
    },
    "geometry": {
      "type": "object",
      "properties": {
        "triangle_count": {
          "type": "integer",
          "minimum": 0
        },
        "vertex_count": {
          "type": "integer",
          "minimum": 0
        },
        "mesh_count": {
          "type": "integer",
          "minimum": 0
        },
        "primitive_count": {
          "type": "integer",
          "minimum": 0
        },
        "material_count": {
          "type": "integer",
          "minimum": 0
        },
        "texture_count": {
          "type": "integer",
          "minimum": 0
        },
        "file_size_bytes": {
          "type": "integer",
          "minimum": 0
        },
        "has_animations": {
          "type": "boolean"
        },
        "has_skinning": {
          "type": "boolean"
        },
        "uses_transparency": {
          "type": "boolean"
        },
        "required_extensions": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        }
      },
      "required": [
        "triangle_count",
        "vertex_count",
        "mesh_count",
        "primitive_count",
        "material_count",
        "texture_count",
        "file_size_bytes",
        "has_animations",
        "has_skinning",
        "uses_transparency",
        "required_extensions"
      ],
      "additionalProperties": false
    },
    "files": {
      "type": "object",
      "properties": {
        "model": {
          "const": "model.glb"
        },
        "thumbnail": {
          "const": "thumbnail.webp"
        },
        "collision": {
          "type": "string",
          "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
        },
        "source": {
          "type": "string",
          "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
        },
        "previews": {
          "type": "array",
          "items": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          }
        },
        "audio": {
          "type": "array",
          "items": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          }
        },
        "animations": {
          "type": "array",
          "items": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          }
        },
        "license": {
          "type": "string",
          "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
        }
      },
      "required": [
        "model",
        "thumbnail"
      ],
      "additionalProperties": false
    },
    "license": {
      "type": "object",
      "properties": {
        "identifier": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "commercial_use": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "modification": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "redistribution": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "attribution_required": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "url": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "derivative_works": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "identifier",
        "commercial_use",
        "modification",
        "redistribution",
        "attribution_required"
      ],
      "additionalProperties": false
    },
    "context": {
      "type": "object",
      "properties": {
        "room_types": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "building_types": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "biomes": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "regions": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "periods": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "seasons": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "weather_conditions": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "condition": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "nominal_dimensions": {
      "anyOf": [
        {
          "type": "object",
          "properties": {
            "unit": {
              "const": "meters"
            },
            "width": {
              "type": "number",
              "exclusiveMinimum": 0
            },
            "height": {
              "type": "number",
              "exclusiveMinimum": 0
            },
            "depth": {
              "type": "number",
              "exclusiveMinimum": 0
            }
          },
          "required": [
            "unit",
            "width",
            "height",
            "depth"
          ],
          "additionalProperties": false
        },
        {
          "type": "null"
        }
      ]
    },
    "footprint": {
      "type": "object",
      "properties": {
        "polygon": {
          "type": "array",
          "items": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 2,
            "maxItems": 2
          },
          "minItems": 3
        },
        "area_m2": {
          "anyOf": [
            {
              "type": "number",
              "minimum": 0
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "polygon"
      ],
      "additionalProperties": false
    },
    "clearance_volumes": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "position": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "rotation": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 4,
            "maxItems": 4
          },
          "type": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "shape": {
            "enum": [
              "box",
              "sphere",
              "cylinder"
            ]
          },
          "dimensions": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          }
        },
        "required": [
          "id",
          "position",
          "rotation",
          "type",
          "shape",
          "dimensions"
        ],
        "additionalProperties": false
      }
    },
    "alternate_bounds": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "bounds": {
            "type": "object",
            "properties": {
              "min": {
                "type": "array",
                "items": {
                  "type": "number"
                },
                "minItems": 3,
                "maxItems": 3
              },
              "max": {
                "type": "array",
                "items": {
                  "type": "number"
                },
                "minItems": 3,
                "maxItems": 3
              },
              "center": {
                "type": "array",
                "items": {
                  "type": "number"
                },
                "minItems": 3,
                "maxItems": 3
              }
            },
            "required": [
              "min",
              "max",
              "center"
            ],
            "additionalProperties": false
          }
        },
        "required": [
          "id",
          "bounds"
        ],
        "additionalProperties": false
      }
    },
    "snap_points": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "type": {
            "type": "string",
            "minLength": 1
          },
          "position": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "rotation": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 4,
            "maxItems": 4
          },
          "compatible_types": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
            },
            "uniqueItems": true
          },
          "tolerance_m": {
            "type": "number",
            "minimum": 0
          },
          "gender": {
            "type": "string",
            "minLength": 1
          },
          "compatible_asset_ids": {
            "type": "array",
            "items": {
              "type": "string",
              "format": "uuid"
            },
            "uniqueItems": true
          },
          "dimensions": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          }
        },
        "required": [
          "id",
          "type",
          "position",
          "rotation",
          "compatible_types"
        ],
        "additionalProperties": false
      }
    },
    "attachment_points": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "type": {
            "type": "string",
            "minLength": 1
          },
          "position": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "rotation": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 4,
            "maxItems": 4
          },
          "node": {
            "anyOf": [
              {
                "type": "string",
                "minLength": 1
              },
              {
                "type": "null"
              }
            ]
          },
          "compatible_types": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
            },
            "uniqueItems": true
          },
          "max_load_kg": {
            "type": "number",
            "minimum": 0
          }
        },
        "required": [
          "id",
          "type",
          "position",
          "rotation"
        ],
        "additionalProperties": false
      }
    },
    "surface_zones": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "type": {
            "type": "string",
            "minLength": 1
          },
          "position": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "rotation": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 4,
            "maxItems": 4
          },
          "normal": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "shape": {
            "type": "string",
            "minLength": 1
          },
          "dimensions": {
            "type": "object",
            "properties": {
              "width": {
                "type": "number",
                "exclusiveMinimum": 0
              },
              "depth": {
                "type": "number",
                "exclusiveMinimum": 0
              }
            },
            "required": [
              "width",
              "depth"
            ],
            "additionalProperties": false
          },
          "clearance_height_m": {
            "anyOf": [
              {
                "type": "number",
                "minimum": 0
              },
              {
                "type": "null"
              }
            ]
          },
          "supported_categories": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
            },
            "uniqueItems": true
          },
          "polygon": {
            "type": "array",
            "items": {
              "type": "array",
              "items": {
                "type": "number"
              },
              "minItems": 2,
              "maxItems": 2
            },
            "minItems": 3
          },
          "max_weight_kg": {
            "type": "number",
            "minimum": 0
          },
          "node": {
            "anyOf": [
              {
                "type": "string",
                "minLength": 1
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "required": [
          "id",
          "type",
          "position",
          "rotation",
          "normal",
          "shape"
        ],
        "additionalProperties": false
      }
    },
    "interaction_points": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "type": {
            "type": "string",
            "minLength": 1
          },
          "position": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "rotation": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 4,
            "maxItems": 4
          },
          "approach_position": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "node": {
            "anyOf": [
              {
                "type": "string",
                "minLength": 1
              },
              {
                "type": "null"
              }
            ]
          },
          "animation_id": {
            "anyOf": [
              {
                "type": "string",
                "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
              },
              {
                "type": "null"
              }
            ]
          },
          "state_id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "clearance_m": {
            "type": "number",
            "minimum": 0
          },
          "required_capabilities": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
            },
            "uniqueItems": true
          }
        },
        "required": [
          "id",
          "type",
          "position",
          "rotation"
        ],
        "additionalProperties": false
      }
    },
    "parts": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "node": {
            "type": "string",
            "minLength": 1
          },
          "parent_part": {
            "anyOf": [
              {
                "type": "string",
                "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
              },
              {
                "type": "null"
              }
            ]
          },
          "pivot": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          }
        },
        "required": [
          "id",
          "node"
        ],
        "additionalProperties": false
      }
    },
    "joints": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1
          },
          "node": {
            "type": "string",
            "minLength": 1
          },
          "type": {
            "enum": [
              "fixed",
              "revolute",
              "prismatic",
              "continuous"
            ]
          },
          "axis": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "unit": {
            "enum": [
              "radians",
              "meters"
            ]
          },
          "minimum": {
            "anyOf": [
              {
                "type": "number"
              },
              {
                "type": "null"
              }
            ]
          },
          "maximum": {
            "anyOf": [
              {
                "type": "number"
              },
              {
                "type": "null"
              }
            ]
          },
          "default": {
            "type": "number"
          },
          "pivot": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "parent_part": {
            "anyOf": [
              {
                "type": "string",
                "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "required": [
          "id",
          "node",
          "type",
          "axis",
          "unit",
          "default"
        ],
        "additionalProperties": false
      }
    },
    "animations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "clip_name": {
            "type": "string",
            "minLength": 1
          },
          "duration_seconds": {
            "type": "number",
            "minimum": 0
          },
          "loop": {
            "type": "boolean"
          },
          "playback_speed": {
            "type": "number",
            "exclusiveMinimum": 0
          },
          "interaction_id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "affected_nodes": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            },
            "uniqueItems": true
          },
          "start_state": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "end_state": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "file": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          }
        },
        "required": [
          "id",
          "clip_name",
          "duration_seconds",
          "loop"
        ],
        "additionalProperties": false
      }
    },
    "states": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "node_transforms": {
            "type": "object"
          },
          "node_visibility": {
            "type": "object"
          },
          "material_changes": {
            "type": "object"
          },
          "animation_id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "mesh_file": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          },
          "transitions": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
            },
            "uniqueItems": true
          }
        },
        "required": [
          "id"
        ],
        "additionalProperties": false
      }
    },
    "material_slots": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1
          },
          "material": {
            "type": "string",
            "minLength": 1
          },
          "label": {
            "type": "string",
            "minLength": 1
          },
          "properties": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
            },
            "uniqueItems": true
          },
          "defaults": {
            "type": "object"
          },
          "allowed_values": {
            "type": "object"
          },
          "texture_replacements": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
            }
          }
        },
        "required": [
          "id",
          "material",
          "properties"
        ],
        "additionalProperties": false
      }
    },
    "customization": {
      "type": "object",
      "properties": {
        "supports_recoloring": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "supports_material_replacement": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "supports_texture_replacement": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "relationships": {
      "type": "object",
      "properties": {
        "family_id": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "collection_ids": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "variant_group_id": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "parent_asset_id": {
          "anyOf": [
            {
              "type": "string",
              "format": "uuid"
            },
            {
              "type": "null"
            }
          ]
        },
        "related_asset_ids": {
          "type": "array",
          "items": {
            "type": "string",
            "format": "uuid"
          },
          "uniqueItems": true
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "variant_attributes": {
      "type": "object"
    },
    "variants": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "asset_id": {
            "type": "string",
            "format": "uuid"
          },
          "attributes": {
            "type": "object"
          },
          "file": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          },
          "material_overrides": {
            "type": "object"
          }
        },
        "required": [
          "id"
        ],
        "additionalProperties": false
      }
    },
    "dependencies": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "asset_id": {
            "type": "string",
            "format": "uuid"
          },
          "version": {
            "type": "integer",
            "minimum": 0
          },
          "file": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          }
        },
        "required": [],
        "additionalProperties": false
      }
    },
    "physics": {
      "type": "object",
      "properties": {
        "body_type": {
          "enum": [
            "static",
            "dynamic",
            "kinematic"
          ]
        },
        "mass_kg": {
          "anyOf": [
            {
              "type": "number",
              "exclusiveMinimum": 0
            },
            {
              "type": "null"
            }
          ]
        },
        "center_of_mass": {
          "anyOf": [
            {
              "type": "array",
              "items": {
                "type": "number"
              },
              "minItems": 3,
              "maxItems": 3
            },
            {
              "type": "null"
            }
          ]
        },
        "friction": {
          "anyOf": [
            {
              "type": "number",
              "minimum": 0
            },
            {
              "type": "null"
            }
          ]
        },
        "restitution": {
          "anyOf": [
            {
              "type": "number",
              "minimum": 0
            },
            {
              "type": "null"
            }
          ]
        },
        "linear_damping": {
          "anyOf": [
            {
              "type": "number",
              "minimum": 0
            },
            {
              "type": "null"
            }
          ]
        },
        "angular_damping": {
          "anyOf": [
            {
              "type": "number",
              "minimum": 0
            },
            {
              "type": "null"
            }
          ]
        },
        "movable": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "pickup_compatible": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "gravity": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "stackable": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "buoyancy": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "navigation": {
      "type": "object",
      "properties": {
        "blocks_navigation": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "walkable": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "climbable": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "walkable_surfaces": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "connections": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "exclusion_volumes": {
          "type": "array",
          "items": {
            "type": "object"
          }
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "procedural": {
      "type": "object",
      "properties": {
        "typical_locations": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "companion_categories": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "companion_asset_ids": {
          "type": "array",
          "items": {
            "type": "string",
            "format": "uuid"
          },
          "uniqueItems": true
        },
        "minimum_spacing_m": {
          "anyOf": [
            {
              "type": "number",
              "minimum": 0
            },
            {
              "type": "null"
            }
          ]
        },
        "preferred_spacing_m": {
          "anyOf": [
            {
              "type": "number",
              "minimum": 0
            },
            {
              "type": "null"
            }
          ]
        },
        "distribution": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "clustering": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "rarity": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "randomization": {
          "anyOf": [
            {
              "type": "object"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "lods": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "level": {
            "type": "integer",
            "minimum": 1
          },
          "file": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          },
          "triangle_count": {
            "type": "integer",
            "minimum": 0
          },
          "screen_coverage_threshold": {
            "type": "number",
            "minimum": 0,
            "maximum": 1
          }
        },
        "required": [
          "level",
          "file",
          "triangle_count"
        ],
        "additionalProperties": false
      }
    },
    "lights": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "position": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "rotation": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 4,
            "maxItems": 4
          },
          "node": {
            "anyOf": [
              {
                "type": "string",
                "minLength": 1
              },
              {
                "type": "null"
              }
            ]
          },
          "type": {
            "enum": [
              "point",
              "spot",
              "directional"
            ]
          },
          "color": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "temperature_k": {
            "type": "number",
            "exclusiveMinimum": 0
          },
          "intensity": {
            "type": "number",
            "minimum": 0
          },
          "intensity_unit": {
            "type": "string",
            "minLength": 1
          },
          "range_m": {
            "type": "number",
            "exclusiveMinimum": 0
          },
          "inner_cone_rad": {
            "type": "number",
            "minimum": 0
          },
          "outer_cone_rad": {
            "type": "number",
            "minimum": 0
          },
          "enabled": {
            "type": "boolean"
          },
          "casts_shadow": {
            "type": "boolean"
          },
          "emissive_material": {
            "type": "string",
            "minLength": 1
          }
        },
        "required": [
          "id",
          "type",
          "position",
          "rotation",
          "intensity",
          "intensity_unit"
        ],
        "additionalProperties": false
      }
    },
    "audio_emitters": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "position": {
            "type": "array",
            "items": {
              "type": "number"
            },
            "minItems": 3,
            "maxItems": 3
          },
          "event_id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "interaction_id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "animation_id": {
            "type": "string",
            "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
          },
          "loop": {
            "type": "boolean"
          },
          "volume": {
            "type": "number",
            "minimum": 0
          },
          "range_m": {
            "type": "number",
            "minimum": 0
          },
          "file": {
            "type": "string",
            "pattern": "^(?!/)(?!.*(?:^|/)\\.\\.(?:/|$))(?!.*[\\\\:]).+$"
          }
        },
        "required": [
          "id",
          "position",
          "event_id"
        ],
        "additionalProperties": false
      }
    },
    "performance": {
      "type": "object",
      "properties": {
        "instancing_compatible": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        },
        "batching_compatible": {
          "anyOf": [
            {
              "type": "boolean"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "provenance": {
      "type": "object",
      "properties": {
        "creator": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "creation_method": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "source_url": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "source_asset_id": {
          "anyOf": [
            {
              "type": "string",
              "minLength": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "references": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "timestamps": {
      "type": "object",
      "properties": {
        "created_at": {
          "anyOf": [
            {
              "type": "string",
              "format": "date-time"
            },
            {
              "type": "null"
            }
          ]
        },
        "updated_at": {
          "anyOf": [
            {
              "type": "string",
              "format": "date-time"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "revision": {
      "type": "object",
      "properties": {
        "previous_version": {
          "anyOf": [
            {
              "type": "integer",
              "minimum": 0
            },
            {
              "type": "null"
            }
          ]
        },
        "deprecated": {
          "type": "boolean"
        },
        "replacement_asset_id": {
          "anyOf": [
            {
              "type": "string",
              "format": "uuid"
            },
            {
              "type": "null"
            }
          ]
        },
        "change_notes": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        }
      },
      "required": [],
      "additionalProperties": false
    },
    "content_hashes": {
      "type": "object",
      "additionalProperties": {
        "type": "string",
        "pattern": "^[a-f0-9]{64}$"
      }
    },
    "extensions": {
      "type": "object"
    }
  },
  "required": [
    "schema_version",
    "taxonomy_version",
    "version",
    "id",
    "name",
    "slug",
    "description",
    "category",
    "subcategories",
    "tags",
    "aliases",
    "style",
    "dimensions",
    "bounds",
    "coordinate_system",
    "origin",
    "materials",
    "colors",
    "environment",
    "placement",
    "collision",
    "geometry",
    "files",
    "license"
  ],
  "additionalProperties": false
}
```

### File: `taxonomy.json`

```json
{
  "version": 4,
  "categories": {
    "architecture": [
      "walls",
      "floors",
      "roofs",
      "doors",
      "windows",
      "stairs",
      "railings",
      "columns",
      "trim",
      "ceilings"
    ],
    "furniture": [
      "seating",
      "armchairs",
      "sofas",
      "chairs",
      "benches",
      "beds",
      "tables",
      "desks",
      "shelving",
      "cabinets",
      "storage",
      "dressers",
      "stools",
      "ottomans"
    ],
    "vegetation": [
      "trees",
      "conifers",
      "evergreens",
      "deciduous",
      "shrubs",
      "grasses",
      "flowers",
      "houseplants",
      "vines",
      "succulents",
      "ground-cover"
    ],
    "vehicles": [
      "cars",
      "trucks",
      "motorcycles",
      "bicycles",
      "trailers",
      "buses",
      "boats"
    ],
    "electronics": [
      "computers",
      "televisions",
      "audio-equipment",
      "phones",
      "point-of-sale"
    ],
    "appliances": [
      "refrigerators",
      "ovens",
      "washers",
      "dryers",
      "small-appliances"
    ],
    "lighting": [
      "lamps",
      "floor-lamps",
      "table-lamps",
      "ceiling-lights",
      "wall-lights",
      "streetlights",
      "candles"
    ],
    "decoration": [
      "art",
      "picture-frames",
      "sculptures",
      "vases",
      "ornaments"
    ],
    "textiles": [
      "rugs",
      "curtains",
      "blankets",
      "pillows",
      "bedding"
    ],
    "kitchenware": [
      "cups",
      "plates",
      "bowls",
      "cookware",
      "utensils"
    ],
    "food-and-drink": [
      "fruit",
      "vegetables",
      "meals",
      "beverages",
      "desserts"
    ],
    "tools": [
      "hand-tools",
      "power-tools",
      "gardening-tools"
    ],
    "machinery": [
      "engines",
      "industrial-equipment"
    ],
    "containers": [
      "boxes",
      "baskets",
      "crates",
      "bottles",
      "jars"
    ],
    "clothing": [
      "tops",
      "bottoms",
      "footwear",
      "accessories"
    ],
    "toys": [
      "plushies",
      "figures",
      "games"
    ],
    "signage": [
      "road-signs",
      "shop-signs",
      "labels"
    ],
    "infrastructure": [
      "roads",
      "sidewalks",
      "fences",
      "bridges",
      "utilities"
    ],
    "terrain": [
      "ground",
      "water",
      "rocks",
      "slopes"
    ],
    "natural-objects": [
      "rocks",
      "logs",
      "branches"
    ],
    "animals": [
      "mammals",
      "birds",
      "fish",
      "insects"
    ],
    "sports-and-recreation": [
      "sports-equipment",
      "outdoor-recreation"
    ],
    "personal-items": [
      "bags",
      "cosmetics",
      "accessories"
    ],
    "office-supplies": [
      "stationery",
      "books",
      "organizers"
    ],
    "building-materials": [
      "lumber",
      "masonry",
      "panels",
      "tiles"
    ],
    "miscellaneous": [
      "other"
    ]
  },
  "materials": [
    "wood",
    "leather",
    "fabric",
    "metal",
    "ceramic",
    "glass",
    "plastic",
    "stone",
    "concrete",
    "bark",
    "foliage",
    "snow",
    "paper",
    "rubber",
    "wicker",
    "soil",
    "water",
    "brick",
    "plaster"
  ],
  "colors": [
    "black",
    "white",
    "gray",
    "brown",
    "dark-brown",
    "cognac-brown",
    "red",
    "orange",
    "yellow",
    "green",
    "dark-green",
    "blue",
    "purple",
    "pink",
    "beige",
    "cream",
    "silver",
    "gold",
    "tan"
  ],
  "tags": [
    "vintage",
    "modern",
    "rustic",
    "upholstered",
    "cognac",
    "reading-chair",
    "wide-armrests",
    "pine",
    "evergreen",
    "snowy",
    "winter",
    "alpine",
    "mature",
    "dense-foliage",
    "leather",
    "outdoor",
    "indoor",
    "modular",
    "industrial",
    "low-poly",
    "ChatGPT",
    "claude"
  ],
  "policy": "Starter vocabulary, not exhaustive. Register new terms centrally before use; preserve existing IDs and increment version for changes."
}
```

### File: `armchair.metadata.example.json`

```json
{
  "schema_version": 1,
  "taxonomy_version": 1,
  "version": 1,
  "id": "5b89cf08-a079-46bb-8373-753332e63143",
  "name": "Vintage Cognac Leather Armchair",
  "slug": "vintage-cognac-leather-armchair",
  "description": "A substantial vintage leather reading chair with wide upholstered armrests and short walnut feet.",
  "category": "furniture",
  "subcategories": [
    "seating",
    "armchairs"
  ],
  "tags": [
    "vintage",
    "leather",
    "upholstered",
    "cognac",
    "reading-chair",
    "wide-armrests"
  ],
  "aliases": [
    "easy chair",
    "lounge chair",
    "reading chair"
  ],
  "style": {
    "id": "stylized-mid-poly",
    "version": 1
  },
  "dimensions": {
    "unit": "meters",
    "width": 0.92,
    "height": 0.88,
    "depth": 0.95
  },
  "bounds": {
    "min": [
      -0.46,
      0,
      -0.475
    ],
    "max": [
      0.46,
      0.88,
      0.475
    ],
    "center": [
      0,
      0.44,
      0
    ]
  },
  "coordinate_system": {
    "handedness": "right",
    "up_axis": "+Y",
    "forward_axis": "+Z",
    "unit": "meters"
  },
  "origin": {
    "type": "bottom-center"
  },
  "materials": [
    "leather",
    "wood"
  ],
  "colors": [
    "cognac-brown",
    "dark-brown"
  ],
  "environment": [
    "indoor"
  ],
  "placement": {
    "surfaces": [
      "floor"
    ],
    "align_to_normal": false,
    "allow_rotation": true,
    "rotation_axes": [
      "y"
    ],
    "allow_scaling": true,
    "uniform_scaling_only": true,
    "requires_support": true,
    "stackable": false,
    "allow_intersection": false
  },
  "collision": {
    "type": "compound",
    "is_solid": true,
    "file": "collision.glb"
  },
  "geometry": {
    "triangle_count": 5200,
    "vertex_count": 3400,
    "mesh_count": 4,
    "primitive_count": 4,
    "material_count": 2,
    "texture_count": 4,
    "file_size_bytes": 850000,
    "has_animations": false,
    "has_skinning": false,
    "uses_transparency": false,
    "required_extensions": []
  },
  "files": {
    "model": "model.glb",
    "thumbnail": "thumbnail.webp",
    "collision": "collision.glb",
    "source": "source/model.blend"
  },
  "license": {
    "identifier": null,
    "commercial_use": null,
    "modification": null,
    "redistribution": null,
    "attribution_required": null
  }
}
```

### File: `validate.py`

```python
"""Validate metadata, package files and basic exported GLB measurements."""
import argparse
import json
import math
import struct
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from PIL import Image
import trimesh

ROOT = Path(__file__).resolve().parent
SCHEMA = json.loads((ROOT / 'asset.schema.json').read_text())
TAX = json.loads((ROOT / 'taxonomy.json').read_text())
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def read_glb(path):
    data = path.read_bytes()
    magic, version, length = struct.unpack_from('<4sII', data)
    if (magic, version, length) != (b'glTF', 2, len(data)):
        raise ValueError('Invalid GLB header')
    size, kind = struct.unpack_from('<II', data, 12)
    if kind != 0x4E4F534A:
        raise ValueError('Missing JSON chunk')
    return json.loads(data[20:20 + size])


def validate(folder):
    meta = json.loads((folder / 'metadata.json').read_text())
    errors = [f'{list(e.absolute_path)}: {e.message}' for e in VALIDATOR.iter_errors(meta)]
    if errors:
        return meta, errors
    def check(condition, message):
        if not condition:
            errors.append(message)
    check(folder.name == meta['slug'], 'Directory must match slug')
    check(1 <= meta['taxonomy_version'] <= TAX['version'], 'Unsupported taxonomy version')
    for sub in meta['subcategories']:
        check(sub in TAX['categories'].get(meta['category'], []), f'Unregistered subcategory: {sub}')
    for key in ('tags', 'materials', 'colors'):
        for term in meta[key]:
            check(term in TAX[key], f'Unregistered {key}: {term}')
    def check_path(value):
        target = (folder / value).resolve()
        check(target.is_relative_to(folder.resolve()) and target.is_file(), f'Missing or unsafe file: {value}')
    for value in meta['files'].values():
        for name in value if isinstance(value, list) else [value]:
            check_path(name)
    if meta['collision'].get('file'):
        check_path(meta['collision']['file'])
    for section in ('lods', 'animations', 'audio_emitters', 'variants', 'dependencies'):
        for record in meta.get(section, []):
            if record.get('file'):
                check_path(record['file'])
    model = folder / 'model.glb'
    if not model.is_file():
        return meta, errors
    gltf = read_glb(model)
    geo = meta['geometry']
    meshes = gltf.get('meshes', [])
    primitives = [pr for mesh in meshes for pr in mesh['primitives']]
    accessors = gltf.get('accessors', [])
    def count(pr):
        return accessors[pr.get('indices', pr['attributes']['POSITION'])]['count']
    def triangles(pr):
        mode = pr.get('mode', 4)
        if mode == 4:
            return count(pr) // 3
        if mode in (5, 6):
            return max(0, count(pr) - 2)
        return 0
    stats = {'triangle_count': sum(map(triangles, primitives)), 'vertex_count': sum(accessors[pr['attributes']['POSITION']]['count'] for pr in primitives), 'mesh_count': len(meshes), 'primitive_count': len(primitives), 'material_count': len(gltf.get('materials', [])), 'texture_count': len(gltf.get('textures', [])), 'file_size_bytes': model.stat().st_size, 'has_animations': bool(gltf.get('animations')), 'has_skinning': bool(gltf.get('skins')), 'uses_transparency': any(m.get('alphaMode', 'OPAQUE') != 'OPAQUE' for m in gltf.get('materials', []))}
    for key, value in stats.items():
        check(geo[key] == value, f'{key}: expected measured {value}, declared {geo[key]}')
    check(set(geo['required_extensions']) == set(gltf.get('extensionsRequired', [])), 'Required extensions mismatch')
    for resource in gltf.get('buffers', []) + gltf.get('images', []):
        uri = resource.get('uri')
        check(not uri or uri.startswith('data:'), 'External GLB resource')
    scene = trimesh.load(model, force='scene', process=False)
    lo, hi = scene.bounds.tolist()
    for key, actual in [('min', lo), ('max', hi), ('center', [(a+b)/2 for a,b in zip(lo,hi)])]:
        check(all(math.isclose(a,b,rel_tol=0.005,abs_tol=0.002) for a,b in zip(actual,meta['bounds'][key])), f'Bounds {key} mismatch: {actual}')
    for axis, a, b in zip(('width','height','depth'),lo,hi):
        check(math.isclose(b-a,meta['dimensions'][axis],rel_tol=0.005,abs_tol=0.002), f'Dimension {axis} mismatch: {b-a}')
    nodes = {n.get('name') for n in gltf.get('nodes', [])}
    for section in ('parts','joints','surface_zones','attachment_points','interaction_points','lights'):
        for record in meta.get(section, []):
            if record.get('node'):
                check(record['node'] in nodes, f'Unknown node: {record["node"]}')
    materials = {m.get('name') for m in gltf.get('materials', [])}
    for record in meta.get('material_slots', []):
        check(record['material'] in materials, f'Unknown material: {record["material"]}')
    if (folder / 'thumbnail.webp').exists():
        with Image.open(folder / 'thumbnail.webp') as im:
            check(im.format == 'WEBP', 'Thumbnail is not WebP')
            im.verify()
    return meta, errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('path', type=Path, nargs='?', default=ROOT / 'assets')
    args = parser.parse_args()
    folders = [args.path] if (args.path / 'metadata.json').is_file() else sorted({x.parent for x in args.path.rglob('metadata.json')})
    if not folders:
        print('No asset packages found; nothing validated.')
        return 1
    seen = {k: set() for k in ('id','slug','name')}
    failures = 0
    for folder in folders:
        try:
            meta, errors = validate(folder)
            for k, values in seen.items():
                value = str(meta.get(k)).casefold()
                if value in values:
                    errors.append(f'Duplicate {k}: {value}')
                values.add(value)
        except Exception as exc:
            errors = [f'Inspection failed: {exc}']
        failures += bool(errors)
        print(f'{folder.name}: {"FAIL" if errors else "PASS (automated checks only)"}')
        for error in errors:
            print(f'  - {error}')
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
```

### File: `build_index.py`

```python
"""Build a searchable JSON index from the asset metadata."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
assets = []
for file in sorted((ROOT / 'assets').rglob('metadata.json')):
    meta = json.loads(file.read_text())
    assets.append({**meta, 'package_path': file.parent.relative_to(ROOT).as_posix()})
(ROOT / 'asset-index.json').write_text(json.dumps(assets, indent=2) + '\n')
print(f'Indexed {len(assets)} assets')
```

### File: `requirements.txt`

```text
jsonschema>=4.22,<5
trimesh>=4,<5
numpy>=1.26,<3
Pillow>=10,<13
```

