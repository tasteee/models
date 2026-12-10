# Porch Builders

Five compatible low-poly exterior pieces: square and turned posts, matching square- and turned-baluster rail bays, and a scrolled corner bracket. The materials share a warm off-white painted profile; source parts are still separately editable in Blender.

- **Posts:** Each uses a grade-center datum, an overhead beam-seat exactly 96 in (2.4384 m) above grade, and common upper/lower rail reference heights.
- **Rail bays:** Both interchangeable designs span 72 in (1.8288 m) center to center. Put `join-left-post-axis` at one post and `join-right-post-axis` at the next. The end geometry overlaps 0.20 in inside the square post leg, not into any neighboring bay. At a corner, use the same post and rotate the next rail bay 90 degrees in plan. Every baluster meets both rails. Top height is 36 in (0.9144 m).
- **Bracket:** Attach `post-beam-inner-corner` at the inside corner beneath an overhead timber, +Z running toward the other post.

The preview porch flooring, structural beam and roof are context only. No architectural load rating or code-compliance dimensions are implied. No gameplay colliders are baked.

![Assembled modular porch](Porch-Builders-Assembled.jpg)

## Matched stair handrail

The separate sloped handrail is a sixth model: one reversible piece for either side of an otherwise **unrailed** 42-in-wide stair with four 6-inch rises and a 48-inch run. Match the stair-origin datum and translate X by +20 or −20 inches (±0.508 m); no yaw or mirroring is needed. The three post seats match the tread tops: 42 in depth at 6 in height, 18 in at 18 in, and 3 in at 24 in. This was checked against the exact tread profile used in the [manufactured-home stair kit](../manufactured-home-exteriors-kit/README.md), but the manufactured-home stairs already have painted wood rails baked into them; don't overlay duplicate rails on those.
