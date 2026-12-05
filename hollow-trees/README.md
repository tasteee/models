# Hollow Trees

Six static deadwood forms: small open and nest, medium open and fitted door, and large open and walk-through. See the [rendered lineup](Hollow-Trees.jpg), [detail studies](Hollow-Tree-Details.jpg), and [asset catalog](catalog.json).

The large walk-through model includes a separate concave trunk collision GLB. Load that file as a static triangle mesh, not as a convex hull or a solid cylinder, to keep the opening clear. Sampled geometry checks verify a 1.24 m wide, 2.04 m tall clearance envelope through both mesh files. This is not a player-controller test. The fitted door is a static closed prop; neither door movement nor automatic navigation is included.

[Greenery checklist](../docs/greenery-library.md)
