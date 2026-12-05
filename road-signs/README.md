# Road Sign Assets

Twelve road signs in the tasteee/models style: stylized mid-poly,
real-world metres, neutral relightable materials. The signs you'd
see driving around Comanche, Texas: stop and yield, speed limits,
street name blades, and the railroad crossbuck. Legends are real
text geometry, so they stay crisp and recolourable.

## Models

| Slug | Description | Height |
| --- | --- | --- |
| road-sign-stop | Red octagon, STOP legend | 2.66 m |
| road-sign-speed-limit-30 | Speed limit 30 | 2.84 m |
| road-sign-speed-limit-25 | Speed limit 25 | 2.84 m |
| road-sign-speed-limit-45 | Speed limit 45 | 2.84 m |
| road-sign-yield | Red-bordered triangle, YIELD legend | 2.60 m |
| road-sign-one-way | White rectangle, black arrow | 2.60 m |
| road-sign-street-name-blades | Two green name blades, CENTRAL AVE / GRAND AVE | 3.25 m |
| road-sign-curve-warning | Yellow diamond, black chevron | 2.94 m |
| road-sign-railroad-crossbuck | Crossed white boards, RAILROAD / CROSSING | 3.25 m |
| road-sign-do-not-enter | Red circle, white bar | 2.78 m |
| road-sign-no-parking | White rectangle, red ring and slash over a P | 2.71 m |
| road-sign-school-zone | Yellow-green pentagon, SCHOOL ZONE | 2.92 m |

Heights are measured from the exported GLBs, not nominal. Speed
limits are the plan's town numbers (30 on Central Ave, 25 and 45
for the slower and faster edges of town), not confirmed from memory.

## Lighting

No model in this collection carries a lamp.

## Files

Per model: `<slug>.glb`, `<slug>.metadata.json`, `<slug>.webp`,
`<slug>-lod1.glb`, `<slug>-lod2.glb`. Plus `catalog.json`,
`RoadSigns-all-12.jpg` (contact sheet) and
`RoadSigns-True-Scale.jpg`.

## Validation

All 12 sidecars pass the self-authored validator and
`docs/published-asset.schema.json`. The kit's own `validate.py` was not
run (see the project README for why).
