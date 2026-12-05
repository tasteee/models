# Streetlight Assets

Twelve outdoor streetlights in the tasteee/models style: stylized mid-poly,
real-world metres, neutral relightable materials. The kind of lights you see
driving down Central Ave (TX-36) in Comanche, Texas, from the cobra heads on
the highway to the decorative lamp posts around the courthouse square.

## Models

| Slug | Description | Height |
| --- | --- | --- |
| streetlight-cobra-single | Tall galvanized cobra head, one arm | 9.48 m |
| streetlight-cobra-double | Tall galvanized cobra head, two arms | 9.48 m |
| streetlight-cobra-short | Short residential cobra head | 6.48 m |
| streetlight-downtown | Dark-green downtown lamp post, lantern | 4.21 m |
| streetlight-downtown-double | Downtown lamp post, two lanterns | 4.96 m |
| streetlight-downtown-basket | Downtown lamp post with hanging basket | 4.61 m |
| streetlight-banner | Downtown lamp post with banner brackets | 5.11 m |
| streetlight-parking-twin | Tall black parking-lot light, twin heads | 7.98 m |
| streetlight-utility-pole | Wooden utility pole with cobra arm | 8.68 m |
| streetlight-gooseneck-wall | Wall-mounted gooseneck storefront light | 0.62 m |
| streetlight-floodlight | Short pole with rectangular flood head | 4.77 m |
| streetlight-bollard | Short bollard path light | 1.06 m |

Heights are measured from the exported GLBs (pole plus head/arm), not nominal.

## Lighting

Every model carries kit section-30 light metadata in its sidecar
(`lights`): a spot or point light with position, colour, colour
temperature (3000 K warm for the downtown lanterns, 4000 K for the
cobra/flood heads), intensity, range, and the emissive `LampLens`
material it belongs to. The glow you see is the emissive lens material;
no lighting is baked into the models.

## Files

Per model: `<slug>.glb`, `<slug>.metadata.json`, `<slug>.webp`,
`<slug>-lod1.glb`, `<slug>-lod2.glb`. Plus `catalog.json`,
`Streetlights-all-12.jpg` (contact sheet) and `Streetlights-True-Scale.jpg`.

## Validation

All 12 sidecars pass the self-authored validator and
`docs/published-asset.schema.json`. The kit's own `validate.py` was not
run (see the project README for why).
