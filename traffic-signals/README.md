# Traffic Signal Assets

Twelve traffic signals in the tasteee/models style: stylized mid-poly,
real-world metres, neutral relightable materials. The signals around
the courthouse square in Comanche, Texas, plus the railroad crossing
and school-zone hardware you'd see driving through town.

## Models

| Slug | Description | Height |
| --- | --- | --- |
| traffic-signal-span-wire | Two poles, sagging wire, hanging signal | 7.02 m |
| traffic-signal-pole-mounted | Side pole, 3-lamp vertical signal | 5.03 m |
| traffic-signal-pole-arrow | Side pole, 4-lamp signal with turn arrow | 5.21 m |
| traffic-signal-horizontal | Mast-arm pole, 3-lamp horizontal signal | 6.50 m |
| traffic-signal-pedestrian | Walk / don't-walk pedestrian signal | 3.35 m |
| traffic-signal-push-button | Short post with crossing push button | 1.13 m |
| traffic-signal-railroad-crossing | Post, crossbuck, twin red lights, bell | 3.87 m |
| traffic-signal-railroad-gate | Post, pivot housing, striped gate arm, lowered | 1.65 m |
| traffic-signal-beacon | Pole, single flashing yellow lamp | 4.81 m |
| traffic-signal-school-flasher | Pentagon school sign, twin yellow flashers | 3.66 m |
| traffic-signal-mast-arm-bare | Pole and mast arm, no heads | 6.50 m |
| traffic-signal-span-wire-poles | Two poles and sagging wire, no heads | 7.02 m |

Heights are measured from the exported GLBs, not nominal.

## Lighting

Every lamp carries kit section-30 light metadata in its sidecar
(`lights`): a spot light with position, colour, intensity (600
candela), range, cone angles, and `enabled` for its default state.
Through signals default to green lit, the arrow signal to the green
arrow, the pedestrian signal to walk, the railroad lights and the
beacon and school flashers to flashing. Lit lamps are emissive
materials; unlit lamps are dark glass. Nothing is baked in.

## Files

Per model: `<slug>.glb`, `<slug>.metadata.json`, `<slug>.webp`,
`<slug>-lod1.glb`, `<slug>-lod2.glb`. Plus `catalog.json`,
`TrafficSignals-all-12.jpg` (contact sheet) and
`TrafficSignals-True-Scale.jpg`.

## Validation

All 12 sidecars pass the self-authored validator and
`docs/published-asset.schema.json`. The kit's own `validate.py` was not
run (see the project README for why).
