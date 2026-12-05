# Clothing Library

A production checklist for 15 reference images. Rows record garments, visible accessories, and reference looks or detail studies to recreate, not necessarily new meshes. Reference IDs are stable and paired with the original images in the owner's private reference index. Use the original when making a piece; if you cannot open it, ask for it rather than reconstructing from this text alone. Match the garment, not the person, pose, brand, store SKU, or styling photo.

## Verified starter exports

- [x] [Low-rise cheeky hipster brief](../undergarment-starter/low-rise-cheeky-hipster-brief.glb) · CL-REF-09 base cut with a distinct cheeky rear shaped from the supplied cut diagram, default black with ivory waist lace; two same-mesh looks. The five cataloged reference prints remain separate look tasks.
- [x] [Lavender underwire balconette bra](../undergarment-starter/lavender-underwire-balconette-bra.glb) · CL-REF-01 starter cut, original micro-dots and plain lavender look. Wing sheerness, exact print and rear fastening are not confirmed.

The starter cuts were refined after review: narrower hipster front and a rounder balconette profile refined to the marked side arc. Both are static shaped samples. Avatar fit, rigging, motion checks, alternate representations, and game-side controls are not complete.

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

## Reference batch two: shared cuts, finishes, and footwear

The numbered looks follow image order (top to bottom; left to right within a row). A checklist row can be a look, a rear-pocket study, or a new construction. It is **not** automatically another garment mesh. Preserve the exact numbered source link in item metadata.

### Base mesh and option decisions

| Reference | Start with | Reuse without a new base | Geometry only where it changes the garment |
| --- | --- | --- | --- |
| CL-REF-09 | One lace-trim hipster/cheeky brief; rear coverage not shown | Cherries, mini hearts, script decals, and independent lace color | Waist and both leg lace strips follow the openings; scallops that affect silhouette get edge geometry |
| CL-REF-10 | One short-inseam boxer-brief / boyshort-style base with a boxer-style center panel | Fabric tile, elastic band design, piping color, contrasting panel colors | Different rise or leg length only if fit tests distinguish it; do not reuse the lace brief |
| CL-REF-11 | One straight-hem knit microshort block and one curved dolphin-hem variant, sharing waist/seat | Color blocks, script or original varsity art, soft cloth and color choices | Turned waistband, eyelets and ties, real side vents, and curved hem/piping; compatible options only |
| CL-REF-12 | One fitted denim-short starter, with a second rise or inseam only if needed | Wash, twill, whiskers, fading, back-pocket artwork, flat wear | Turned cuffs expose reverse denim; actual edge tears, hanging threads, side lacing, bulky or functioning pockets and zipper pulls use geometry |
| CL-REF-13 | One shared jeans block with a slim bootcut and wide flare fit; try a silhouette morph before splitting the mesh | Washes, embroidery, stud placement masks, pocket graphics, labels | Opening width, high-rise waist, fitted knee and exaggerated bell are shape changes; buckles and bulky pocket flaps are separate pieces |
| CL-REF-14 | One molded smooth-cup bra block for compatible views; reuse brief/boyshort blocks only if front and back coverage agree | Cup prints, matching band prints and independent binding colors | Cup coverage, bridge, strap position, and actual boyshort/brief leg cut cannot be fixed in texture |
| CL-REF-15 | Nine boot/heel designs with reusable toe blocks, soles, or shaft workflows where compatible | Leather/suede color, knit grain, fur textures, hardware finishes | Heel type and arch, sole and foot angle, shaft height/folds, laces and bulky cuffs dictate real geometry |

### Shared pattern, finish and trim registry

Use editable source tiles and placed decals as separate resources; use color palettes per look and preserve fabric-scale repeat along the grain. Names below are stable starting IDs, not a commitment to materialize all combinations.

- **Repeat tiles:** `micro-cherries`, `micro-heart`, `scattered-lips`, `woodland-camo` (olive/blush and tonal blush palettes), `rose-spray`, `buffalo-check`, `mini-monogram`, `varsity-outline-large`, `varsity-outline-small`, `scattered-script`. Checks can accept a separate mini icon layer.
- **Placed graphics:** `center-script`, `hem-collegiate-mark`, `large-varsity-panel`, `skull-accent`, `british-flag-panel`, `wing-pocket`, `cross-motif`, `scroll-embroidery`, and `waist-yoke-scroll`. Recreate the graphic treatment and placement with original lettering and motifs instead of tracing brand logos, trademarks, or product tags. Use original script for front slogans.
- **Surface treatments:** Stretch jersey, microfiber, heather knit, floral lace, tonal elastic, washed denim, contrast thread, stonewashed creases, leather, suede, rib knit, and sheared plush. Denim wash, wear, weave and true openings are separate controls. Confirm that the wash follows real panels and fades at bends without masquerading as a silhouette change.
- **Geometry options:** Lace strips by opening, boxed waist elastic, folded waist or cuff, drawstring/cord with matching eyelets, dolphin hem binding, pocket shell and flap, zipper tape/pull, a small number of fray strands, side lacing, belt with buckle, boot shaft cuff, toe, heel, sole unit, lace path, and hardware. Use one shared attachment contract; disable options that have no matching support or clip into neighboring layers. A flat art pocket and a pocket that should cast a shadow are not equivalent.

### CL-REF-09 · Five lace-trim briefs (top to bottom)
- [ ] CL-09-01 · Black base, scattered pink cherries, black scalloped lace. Tile: micro-cherries.
- [ ] CL-09-02 · Black base, pale scattered hearts with small accent marks, blush lace. Tile: micro-heart; accent marks can be an original secondary tile.
- [ ] CL-09-03 · Deep burgundy base, tonal lace, light center script. Use a placed original decal.
- [ ] CL-09-04 · Pale pink base, red hearts and red lace. Same heart tile, new palette and binding.
- [ ] CL-09-05 · Soft pink base and tonal pale lace with a red center script. Use a placed original decal.

### CL-REF-10 · Seven boxer-brief / boyshort looks
- [ ] CL-10-01 · White jersey with scattered red lips, red band and piping.
- [ ] CL-10-02 · Blush/olive/charcoal camouflage and dark contrast trim.
- [ ] CL-10-03 · Tonal blush camouflage, self-colored seams and broad pale band.
- [ ] CL-10-04 · Aqua ground with red/pink roses, matching aqua band and trim.
- [ ] CL-10-05 · Solid teal with white leg and center-panel piping; tonal elastic.
- [ ] CL-10-06 · Black-white buffalo checks with small contrast silhouette marks and black piping.
- [ ] CL-10-07 · Heather gray with tiny tonal symbols, pale band and white piping. Build an original repeat rather than tracing the monogram.

### CL-REF-11 · Ten jersey lounge / athletic short looks
- [ ] CL-11-01 · R1 left: gray body, cream wide waistband and pale tied cord, small placed collegiate graphic.
- [ ] CL-11-02 · R1 right: black body, blush contrast waistband and cord, pink skull accent and small waistband icons.
- [ ] CL-11-03 · R2 left: black straight leg, high folded waistband, fine cursive front artwork.
- [ ] CL-11-04 · R2 right: off-white straight leg, gray contrast waistband with extended cord, faint top-corner art.
- [ ] CL-11-05 · R3 left: pale gray body, broad light folded waistband, metallic-looking script.
- [ ] CL-11-06 · R3 right: dark navy/black, long light tie, small side vents, small hem mark.
- [ ] CL-11-07 · R4 left: brown rib/textured fabric, broad tonal waistband, ivory tie and vertical side lettering.
- [ ] CL-11-08 · R4 right: black microshort with a narrow elastic top and large light varsity artwork at center.
- [ ] CL-11-09 · R5 left: deep navy, a turned band with visible thickness, small front mark.
- [ ] CL-11-10 · R5 right: heather gray runner short with a rounded dolphin hem, white wraparound piping and bow.

### CL-REF-12 · Ten denim-short views
- [ ] CL-12-01 · R1 left: faded dark indigo, ragged short hem, light front abrasions and five-pocket styling.
- [ ] CL-12-02 · R1 right: pale/medium wash, broad rolled cuffs, contrast reverse denim and front wear patches.
- [ ] CL-12-03 · R2 left: medium-blue distressed cutoff, asymmetric rip placement and hanging front fray.
- [ ] CL-12-04 · R2 right: smoked dark denim, lean straight clean hem, exaggerated thigh whiskers and warm metal button.
- [ ] CL-12-05 · R3 left: softened blue, narrow uneven cuff, visible abraded patches and short frayed edge.
- [ ] CL-12-06 · R3 right: **rear study**, dark denim with bold British-flag rear pocket panels. Pair with a confirmed front if one is identified; don't invent a second cut from a rear-only view.
- [ ] CL-12-07 · R4 left: dark brown/black, contrasting horizontal front zip-pocket accents, dark clean hem.
- [ ] CL-12-08 · R4 right: dark-indigo cuffed short with large left-front British-flag panel, small rips and turned hem.
- [ ] CL-12-09 · R5 left: black cuffed short with external metal eyelets and hanging side lacing, visible pocket contrast.
- [ ] CL-12-10 · R5 right: faded indigo with uneven outward folds and exposed reverse cloth at the leg openings.

### CL-REF-13 · Fifteen jean views (10 fronts, 5 rear-pocket studies)
- [ ] CL-13-01 · R1C1: muted olive-indigo, broad bell with seam decoration and streaked vintage wash.
- [ ] CL-13-02 · R1C2: light vintage blue, slimmer opening, visible front pocket stitching.
- [ ] CL-13-03 · R1C3: black exaggerated flare with higher belted waist and two offset buckles.
- [ ] CL-13-04 · R1C4: mid/dark indigo, wide flared hem, plain pockets and front wash.
- [ ] CL-13-05 · R1C5: muted blue, straighter upper-to-lower-leg line, subtle front wear.
- [ ] CL-13-06 · R2C1: gray/olive wash bell, long dotted seam trim and contrasting worn center leg.
- [ ] CL-13-07 · R2C2: deep indigo fitted flare, decorative side seams, separate diagonal belt and oversized buckle.
- [ ] CL-13-08 · R2C3: smoky charcoal fade, cross-like decoration above knees and stacked lower-leg creases.
- [ ] CL-13-09 · R2C4: high-waisted charcoal flare with original curled embroidery/stud layouts at hips and hems.
- [ ] CL-13-10 · R2C5: black/dark gray wide flare, strong outer seam lines and restrained thigh fading.
- [ ] CL-13-11 · R3C1 rear: dark blue, pointed pocket flaps, bright hardware and decorated back waistband.
- [ ] CL-13-12 · R3C2 rear: navy, small original wing-like contrast pocket art with strong yoke seam.
- [ ] CL-13-13 · R3C3 rear: deep blue, warm-colored dense ornate pocket embroidery.
- [ ] CL-13-14 · R3C4 rear: blue, bright scroll/cross pocket art and decorated back yoke.
- [ ] CL-13-15 · R3C5 rear: charcoal, bright original ornamental pockets and decorated back waistband. Audit rear pairings before counting any as separate cut or product.

### CL-REF-14 · Branded-reference molded bras and coordinating bottoms
- [ ] CL-14-01 · Bra, upper left: black ground with multicolor repeated college lettering on the cup panels; dark straps.
- [ ] CL-14-02 · Bra, top right: bright fuchsia with oversized dark outlined lettering; cup bridge partially obscured.
- [ ] CL-14-03 · Bra, central: solid saturated hot-pink molded cups, minimal/no visible print.
- [ ] CL-14-04 · Bra, left edge: heather gray with oversized black outlined blocks. Partially cropped; match existing molded cut only if confirmed.
- [ ] CL-14-05 · Bra, lower center: pink, coral and gray gradient cups with pale outlined letters.
- [ ] CL-14-06 · Bra, right center: black with large white outline lettering / black-white treatment. Overlap obscures straps and center details.
- [ ] CL-14-07 · Bottom, lower left under cups: solid fuchsia with black binding and black elastic.
- [ ] CL-14-08 · Bottom/variant study, partially obscured diagonal center: dark base and multicolor college-letter repeat. Garment type and boundaries provisional; don't invent additional pieces behind it.
- [ ] CL-14-09 · Bottom, right: hot pink/white and cool-gray varsity print with black contrast piping and elastic.
- [ ] CL-14-10 · Bottom, lower right: cool gray with black large lettering and fuchsia leg binding.
- [ ] CL-14-11 · Bottom, foreground: black with multicolor script print and striped elastic waist. Front dip suggests a narrower coverage than the boxer briefs; confirm the cut. Pink dots in the photo background are not an additional item.

### CL-REF-15 · Nine footwear designs (three rows)
- [ ] CL-15-01 · R1C1: black tall slouched leather boots, broad buckle straps, shaped toe platform and thin high heel.
- [ ] CL-15-02 · R1C2: tan tall front-laced platforms with ivory shearling-style edging and deep chunky sole/heel.
- [ ] CL-15-03 · R1C3: tan suede-like multi-buckle slouch boots, taller shafts than the collage's “ankle boots” caption suggests, tapered heel and rounded toe.
- [ ] CL-15-04 · R2C1: ivory moon-style snow boots, wide padded shaft/sole, ties and pom-style attachments. No brand mark.
- [ ] CL-15-05 · R2C2: taupe fur-cuff ankle platform heel with buckle band, deep front platform and slender heel. No logo buckle.
- [ ] CL-15-06 · R2C3: black short slouch-wrapped boot-heels, folded wrap, small metal accent and dark stiletto profile.
- [ ] CL-15-07 · R3C1: ivory layered platform boots, long ribbed knit look, wide toe platform and block heel.
- [ ] CL-15-08 · R3C2: white tall lace-up pointed stiletto boots; use individual eyelets and lacing with secure modeled endpoints.
- [ ] CL-15-09 · R3C3: ivory tall plush wraps with soft buckled straps and sharp dark slender heels; respect cuff softness without merging it into the shoe body.

## Definition of done

An item is ready after the photo-linked design notes, verified mesh/variant IDs, scaled UVs, named slots and trims, and relevant worn or display form all agree. Inspect front/back/side and close/game views. Check hems, seams, straps, trim attachments, layering, body fit in the intended poses, hanger contact, dot scale across UV islands, and behavior against a light and dark background for cutout/sheers. Don't mark optional folds or size fits shipped unless tested. Preserve editable source and material maps. Publish original model assets and their metadata, not the third-party/source photos.
