# Utility Pole Assets

Twelve utility poles in the tasteee/models style: stylized mid-poly,
real-world metres, neutral relightable materials. The wooden poles
you'd see along Central Ave in Comanche, Texas, plus the steel
monopole and the small detail pieces.

## Models

| Slug | Description | Height |
| --- | --- | --- |
| utility-pole-single-crossarm | Wooden pole, one crossarm, 3 insulators | 9.00 m |
| utility-pole-double-crossarm | Wooden pole, two crossarms, 6 insulators | 9.00 m |
| utility-pole-transformer | Wooden pole with transformer can | 9.00 m |
| utility-pole-streetlight-arm | Wooden pole with cobra head on an arm | 9.00 m |
| utility-pole-guy-wire | Wooden pole with guy wire and anchor | 9.01 m |
| utility-pole-steel-monopole | Tall galvanized steel pole, no crossarm | 12.25 m |
| utility-pole-insulator-cluster | Short stub, crossarm, 4 insulators | 2.00 m |
| utility-pole-drop-lines | Pole with drop wires to a service post | 9.00 m |
| utility-pole-service-short | Short 5 m service pole | 5.00 m |
| utility-pole-leaning | Weathered pole leaning 8 degrees | 8.94 m |
| utility-pole-crossarm-spare | Short stub with a spare crossarm | 1.20 m |
| utility-pole-birds-nest | Wooden pole, crossarm, twig nest with eggs | 9.00 m |

Heights are measured from the exported GLBs, not nominal.

## Lighting

Only the streetlight-arm variant carries a lamp: one kit
section-30 spot light in its sidecar, 4000 K, 800 candela,
pointing down from the cobra head, with an emissive lens
material. Nothing is baked in.

## Files

Per model: `<slug>.glb`, `<slug>.metadata.json`, `<slug>.webp`,
`<slug>-lod1.glb`, `<slug>-lod2.glb`. Plus `catalog.json`,
`UtilityPoles-all-12.jpg` (contact sheet) and
`UtilityPoles-True-Scale.jpg`.

## Validation

All 12 sidecars pass the self-authored validator and
`docs/published-asset.schema.json`. The kit's own `validate.py` was not
run (see the project README for why).
