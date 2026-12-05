# Clothing Library

A production checklist for eight reference images. Every row below records a garment or visible accessory to make, not necessarily a new mesh. Reference IDs are stable and paired with the original images in the owner's private reference index. Use the original when making a piece; if you cannot open it, ask for it rather than reconstructing from this text alone. Match the garment, not the person, pose, brand, store SKU, or styling photo.

## What to model, and what to reuse

- **New silhouette = geometry.** Neckline, strap position and support, fit, hem length, actual folds, cup shape, rise, leg openings, sole/heel, and garment construction can all change the base mesh. A crew-neck tee and a fitted baby tee may need separate cuts. The same crew-neck tee in five graphics needs one cut. Bikini, hipster, and boyshort bottoms are distinct cuts, even when all share the same fabric.
- **New print = a shared pattern or decal.** Register a pattern once as an original repeat tile with a declared real-world repeat size and grain direction. UVs map the fabric onto each panel. A size preset or a differently shaped panel doesn't stretch the repeat to fill the UV island. A chest graphic is a placed decal, not a tiled fabric, and uses a separate UV placement or an authored mask.
- **New fabric = a material.** A polka-dot motif can live on matte stretch cotton, sheer mesh, or satin. The material defines opacity, roughness, normal detail, sheen and edge behavior. Keep the motif, colors, and scale separate from the fabric response. Use measured opacity/normal maps for fine lace or weave; model it where the outer edge or open structure changes the silhouette.
- **New trim = swap when the cut supports it.** Bows, compatible buckle variants, studs, straps with matching sockets, and decorative chains can be separate geometry. Piping, ribbon, contrast stitching and embroidery can use named material slots or masks. A strap removal or ruffle change that alters the neckline, support, construction or silhouette is a geometry change, not a color swap. Don't make every trim combination valid on every base.
- **Good silhouette over a fixed triangle count.** Author smooth necklines, rounded cups, moving folds, clear hems and layers. Concentrate geometry at contour, articulation and close-up details. Use surface detail for micro-fibers/dots and use fewer polygons for distant instances. Check silhouette and deformation at game camera distances, then budget based on measured screen cost, layers and transparency. No arbitrary cap or hyperreal requirement.

## A single design can have worn, hung, and folded forms

A wearable dress and the same dress on a hanger share an item ID, panel layout, material/print IDs, colors and trim selection. They do **not** have to share an exported triangle mesh.

- **Worn:** Fit to a named reference body in the agreed neutral pose, then weight to the avatar skeleton if it is to be animated. Use garment sizing presets or fitted meshes based on body measurements (bust/underbust where relevant, waist, hip, shoulder width, torso and length), plus fit allowances. Use morphs only when topology is shared and the useful range passes clipping checks. Major silhouette or construction changes need a separate fitted mesh; do not uniformly scale a fitted dress or assume one size fits every avatar. Validate poses and layering with the body and underlayers that will actually be used.
- **Hung:** Use the same panel pattern to drape over a specific support. Spaghetti straps can sit on a notched hanger; a halter can use its neck loop if supported safely, or clips; a strapless dress needs a clip hanger or purpose-made display support, not invisible shoulder straps. Preserve print and trim but let the empty bust flatten and fabric hang differently. Bake the drape in Blender and use a named support anchor at the hanger or rack location. Make hanger hardware separate and reusable. Publish one display size first unless a size difference needs to be visible in the scene.
- **Folded / laid-flat (when needed):** An optional third static cloth mesh for shelves, counters and scenes. Reuse the same pattern/material IDs; choose an intentional fold that preserves the garment's identity.
- **Prototype recommendation:** One plain spaghetti-strap mini dress with a small original polka-dot option, two validated avatar fits, and one hung drape. Use the same UV repeat in both wearable fits and the hanger mesh. If that works, prove the same dot tile on a different mesh such as a bikini brief or a boyshort. For the first in-reference prototype, the forest-green mini dress is the best drape test; the floral tights are the simplest material-variant test. No real-time cloth simulation is required for this first version.
- **Don't confuse the examples:** Halter is supported around the neck; strapless and spaghetti-strap necklines are different cuts. The skirt/panel block, print, hems and compatible trims may still be shared. Length is a separately specified silhouette, not determined by the neckline.

### Source of truth

Use one manifest per item rather than one top-level catalog entry per color, size, or pose. Link shared resources by stable IDs, then enumerate only approved combinations. A conceptual record for the prototype:

```json
{
  "id": "dress-spaghetti-mini",
  "cut": "mini-dress.spaghetti",
  "variants": {
    "plain": { "fabric": "matte-stretch", "pattern": null },
    "micro-dot": { "fabric": "matte-stretch", "pattern": "micro-polka-dot", "repeatMm": 35 }
  },
  "representations": [
    { "form": "worn", "fit": "body-A", "mesh": "worn-body-a.glb" },
    { "form": "worn", "fit": "body-B", "mesh": "worn-body-b.glb" },
    { "form": "hung", "fit": "display-standard", "support": "hanger-notched", "mesh": "hung.glb" }
  ]
}
```

Keep the outfit list browseable by cut, collection, fabric, and silhouette. In the game, resolve item ID + look + representation + fit to the appropriate combination. Start with the external manifest and standard GLBs with a default material. Consider [Khronos material variants](https://raw.githubusercontent.com/KhronosGroup/glTF/main/extensions/2.0/Khronos/KHR_materials_variants/README.md) only after verifying viewer support; the extension handles curated material changes on the same geometry, not size, drape, or inter-garment asset reuse. Keep a conventional default GLB preview so buyers and collaborators can still view the base asset.

## Reference checklist

Accessories are tracked but not counted as garments. A front/back comparison is one look. Small or obscured pieces are marked as uncertain, not invented. Every catalog row retains its reference ID in the item metadata, even when the geometry is reused. Use original, unbranded patterns, graphics, clasps, and jewelry.

### CL-REF-01 · Lavender dotted balconette
- [ ] CL-01-01 · Lavender balconette bra. Curved underwire cup silhouette, sheer lavender side panels, dark scalloped cup edge, dark split-section straps, and small lavender bows near the straps and at center. Tiny burgundy marks are visible; exact motif is uncertain. **Geometry:** balconette base with separate bows/binding; use a repeat motif material rather than modeled dots. Rear fastening is not visible.

### CL-REF-02 · Black moto and flared skirt
- [ ] CL-02-01 · Cropped black leather moto jacket. Large lapels, asymmetric metal zip, sleeve zips and buckled straps. **Geometry:** shared moto base candidate with CL-07-02 if flat cuts match. Keep on-body pose separate from jacket cut.
- [ ] CL-02-02 · Black high-waisted flared mini skirt. Smooth waist, wide soft folds and rounded skater hem; not an accordion-pleat skin. **Geometry:** flared mini skirt base.
- [ ] CL-02-03 · Sheer black tights. Visible through the upper legs. **Geometry:** reuse tights base with CL-05-03; sheer solid black material.
- [ ] CL-02-04 · Opaque ribbed over-knee socks or legwear. Distinct ribbed upper cuff above knee; foot is cropped. **Geometry:** provisional over-knee sock base, confirm foot construction.
- [ ] CL-02-A1 · Accessory: black quilted flap bag, gold-tone chain and generic rectangular clasp. Original clasp, no logo.
- [ ] CL-02-A2 · Accessory: small gold-tone ring; exact face ornament is unclear.

### CL-REF-03 · Sparkled strapless one-piece and fuzzy coat
- [ ] CL-03-01 · Black strapless ruched one-piece, possibly a bodysuit or fitted romper. Straight top, velvet-like finish, scattered pinpoints, and short leg openings. **Geometry:** ruched strapless one-piece; confirm lower construction and closure before locking cut. Sparkle is shared material detail unless close-ups require raised stones.
- [ ] CL-03-02 · Black plush faux-fur coat. Open front, broad fluffy collar, oversized sleeves, thick cuffs and a longer hem; soft volume with silhouette-defining tufts.
- [ ] CL-03-03 · Black over-the-knee boots, provisional. Only tall shafts and part of a zip are visible; toe, sole and heel are cropped. Do not merge with shorter boot bases by default.
- [ ] CL-03-A1 · Accessory: silver-tone multi-strand thigh chain or garter, with a wider decorative lower strand.

### CL-REF-04 · Gothic corset mini and slouch boots
- [ ] CL-04-01 · Black corset-bodice mini dress. Fitted structured bodice, sparkled layered ruffle skirt, off-shoulder sheer ruffles and long spiral streamers. **Geometry:** dress base with separate translucent streamers and edge trims; same outfit shown front and back.
- [ ] CL-04-02 · Black knee-high slouch boots. Pooled shaft folds, pointed/almond toe, medium chunky block heel. **Geometry:** slouch boot family, not a simple recolor of the platform or sleek boot.

### CL-REF-05 · Tailored black outfit and floral tights
- [ ] CL-05-01 · Cropped tailored black blazer with lapels, fitted long sleeves and two gold-tone buttons. **Geometry:** separate structured blazer, not the zip-front moto jacket.
- [ ] CL-05-02 · Fitted black mini dress with a straight-looking front neckline and deep skirt pleats. Shoulder/strap construction is hidden by hair and blazer; don't assume strapless. **Geometry:** tailored pleated dress; keep its layer independent of the blazer.
- [ ] CL-05-03 · Black sheer floral lace tights. **Geometry:** same tights silhouette as CL-02-03 where the waist/foot design matches, with original floral lace repeat, mapped opacity, and finer surface detail.
- [ ] CL-05-04 · Black glossy pointed stiletto pumps, with a small gold-tone buckle on the ankle/back strap.
- [ ] CL-05-A1 · Accessory: structured black mini top-handle handbag with a small front buckle and gold-tone hardware.
- [ ] CL-05-A2 · Accessory: gold-tone hoop earrings, paired.
- [ ] CL-05-A3 · Accessory: fine gold-tone necklace with a small round pendant.
- [ ] CL-05-A4 · Accessory: slim gold-tone wrist chain/bracelet, visible on both views.

### CL-REF-06 · Brown fold-over knit and white pleated mini
- [ ] CL-06-01 · Fuzzy cocoa off-shoulder cropped knit, fold-over neckline and wide gathered sleeves. Narrow shoulder straps are visible above the fold; whether built in or an underlayer is unclear. **Geometry:** knit sweater; record strap ambiguity rather than inventing a separate hidden top.
- [ ] CL-06-02 · White wide-pleat mini skirt. Structured high waist, wide front pleats, belt loops and slight hem flare. **Geometry:** skirt base, independent of belts.
- [ ] CL-06-03 · Brown knee-high slouch boots. Tall gathered shafts, multiple buckle straps, chunky platform and block heel. **Geometry:** share a shaft pattern workflow with CL-04-02; platform, toe/heel and buckles need distinct construction.
- [ ] CL-06-A1 · Accessory: wide white/cream belt and large rectangular buckle.
- [ ] CL-06-A2 · Accessory: second slim brown belt/strap with a long trailing end, layered in the waist styling. Exact keeper construction is not clear.

### CL-REF-07 · Green asymmetrical mini and sleek boots
- [ ] CL-07-01 · Forest-green asymmetrical mini dress. One wide diagonal shoulder section, a narrow visible dangling tie/strap at the other side, ruched fitted torso, and two flounced skirt tiers. **Geometry:** asymmetrical top construction with layered drape; unseen back remains open as a design decision.
- [ ] CL-07-02 · Black leather moto jacket with a silver-tone cuff zip, worn slipped off one shoulder. **Geometry:** reuse the CL-02-01 pattern only if jacket cut and dimensions work; author a slipped-off worn pose separately.
- [ ] CL-07-03 · Sleek black knee-high boots. Narrow shaft, pointed toe, lightly gathered ankles. **Geometry:** distinct from the heavy slouch/platform boots; rear heel isn't clear enough to specify precisely.
- [ ] CL-07-A1 · Accessory: silver-tone short clip chain with a pale plush bear charm. A bag attachment is not clear enough to catalog as another bag.

### CL-REF-08 · Black keyhole halter and chain belt
- [ ] CL-08-01 · Black halter mini dress, neck band, teardrop keyhole with silver-tone studs, low open back, gathered waist and tiered flounces. **Geometry:** halter/keyhole cut, separate stud trim, no need to bake studs into the fabric print.
- [ ] CL-08-A1 · Accessory: draped silver-tone chain waist belt with ring and star accents and a hanging chain tail; use separate wearing attachment.
- [ ] CL-08-A2 · Accessory: silver-tone hoop earrings. Recolor existing hoop mesh if size and section match CL-05-A2.
- [ ] CL-08-A3 · Accessory: stacked silver-tone bangles, both wrists. Shared ring/bangle trim can be instanced.

## Definition of done

An item is ready after the photo-linked design notes, verified mesh/variant IDs, scaled UVs, named slots and trims, and relevant worn or display form all agree. Inspect front/back/side and close/game views. Check hems, seams, straps, trim attachments, layering, body fit in the intended poses, hanger contact, dot scale across UV islands, and behavior against a light and dark background for cutout/sheers. Don't mark optional folds or size fits shipped unless tested. Preserve editable source and material maps. Publish original model assets and their metadata, not the third-party/source photos.
