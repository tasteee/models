# Aquarium Shop Props

Ten original low-poly pieces for a neighborhood aquarium shop: a three-tier freshwater display rack, counter with a lift-out drip trough, a transport bag in a cup, a hook rack, substrate and propagation trays, manifold, curing tub, test rack and maintenance cart.

[Assembled preview](Aquarium%20Shop%20-%20Assembled.jpg) · [Example placement transforms](sample-layout.json) · [Export checks](fit-proof.json)

## Place at asset scale

- Models are in meters, glTF +Y up with the prop face generally toward +Z. The tank display has a 1.44 m wide rack. The cabinet worktop is about 0.89 m above its floor origin.
- Mount the cleaning rack and tubing manifold using their wall-back datum. Props with a base datum sit on their modeled feet or bottom plane. The caster wheels meet the floor at the cart's zero-height origin.
- The bagging counter's drip trough, the curing tub's half hood, and the quarantine tank each export as independent, named mesh nodes. Move or hide the named part separately; no animation or collider is included.
- The display panes, transport bag, vial walls and water use see-through GLB materials. Some viewers sort multiple overlapping transparent surfaces differently. Plants, fish, water and hardware are stylized static geometry; no game behavior, live-animal setup guidance, chemistry or plumbing simulation is included.
- The [existing zoo aquarium kit](../low-poly-zoo-aquarium/catalog.json) contains wall, jellyfish and touch tanks. None were re-exported for this set. Preview walls and plinths are staging only.
