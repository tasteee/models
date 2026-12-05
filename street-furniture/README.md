# Street Furniture Assets

Twelve street furniture pieces in the tasteee/models style:
stylized mid-poly, real-world metres, neutral relightable
materials. The small stuff you'd see around Comanche, Texas:
hydrant, mailboxes, bench, trash can, bus stop, newspaper box,
parking meter, wheel stop, guardrail, cone, and sand barrel.

## Models

| Slug | Description | Height |
| --- | --- | --- |
| street-furniture-fire-hydrant | Red fire hydrant, domed top, three caps | 0.89 m |
| street-furniture-mailbox-usps | Blue USPS collection mailbox, rounded top | 1.35 m |
| street-furniture-mailbox-residential | Silver curbside mailbox on a wooden post | 1.36 m |
| street-furniture-bench-green | Green park bench, cast-iron ends | 0.95 m |
| street-furniture-trash-can | Concrete trash barrel, open top | 0.82 m |
| street-furniture-bus-stop | BUS STOP sign on a galvanized post | 2.80 m |
| street-furniture-newspaper-box | Red newspaper vending box, slanted lid | 1.10 m |
| street-furniture-parking-meter | Gray parking meter on a post | 1.38 m |
| street-furniture-parking-stop | Concrete wheel stop | 0.23 m |
| street-furniture-guardrail | Galvanized guardrail on wooden posts | 0.78 m |
| street-furniture-traffic-cone | Orange traffic cone, white band | 0.73 m |
| street-furniture-sand-barrel | Yellow sand barrel, black band | 0.95 m |

Heights are measured from the exported GLBs, not nominal.

## Lighting

No model in this collection carries a lamp.

## Files

Per model: `<slug>.glb`, `<slug>.metadata.json`, `<slug>.webp`,
`<slug>-lod1.glb`, `<slug>-lod2.glb`. Plus `catalog.json`,
`StreetFurniture-all-12.jpg` (contact sheet) and
`StreetFurniture-True-Scale.jpg`.

## Validation

All 12 sidecars pass the self-authored validator and
`docs/published-asset.schema.json`. The kit's own `validate.py` was not
run (see the project README for why).
