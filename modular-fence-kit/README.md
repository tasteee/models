# Modular Fence Kit

Eight fence styles: each has a panel and a reusable matching post. Three chain-link gate assemblies come with both end posts and moving leaves. **19 independent GLBs**, at real-world scale.

![Modular Fence Kit](Modular-Fence-Kit.jpg)

| Style | Nominal panel span | Nominal height | Good for |
| --- | ---: | ---: | --- |
| Residential chain link | 2.40 m | 1.22 m | Backyards and home lots |
| Cedar privacy | 2.40 m | 1.83 m | Backyards and property lines |
| Western barbed wire | 3.00 m | 1.16 m posts | Ranches and roadside fields |
| Commercial chain link | 3.00 m | 2.44 m | Service yards and commercial lots |
| White picket | 2.40 m | 0.95 m | Front walks and older houses |
| Split rail | 2.70 m | 1.16 m posts | Ranch entrances and public green space |
| Black ornamental iron | 2.40 m | 1.54 m | Civic lots, manicured grounds, and historic yards |
| Welded-wire garden | 2.40 m | 1.14 m | Gardens, back lots, and close-in property lines |

Heights above describe the style reference. Cap tips and sculpted post shapes differ; measured bounds are in each metadata file.

## Placement

- GLBs use meters and **+Y up**. Panels start at grade at `snap_start` and run along local **+X** to `snap_end`. Their end points are nominal post centers, not visual mesh edges.
- Set a matching post’s `post_center` at a joint. Use only one post per joint. A matching post serves the end, line, and corner positions through rotation; height and materials are fixed. Typical panel boards or rails are designed to touch or enter the matching post.
- Gates already include heavy end posts. Join the neighboring panels directly to the gate's snap anchors; don't place additional posts there.
- Place the modules level for the cleanest fit. On slopes, step the panels and offset neighboring heights or use a dedicated slope adaptation. This kit does not deform panels to terrain automatically.

## Gates and game integration

| Gate | Post centers | Approx. clear at 90° |
| --- | ---: | ---: |
| Residential walk | 1.20 m | 1.07 m |
| Commercial walk | 1.35 m | 1.19 m |
| Commercial double vehicle | 4.80 m | 4.53 m |

Every gate has **Open**, **Close**, and **Open_Close_Demo** animation clips. The GLB loads closed. Hinges use local +Y rotation, with opposing signs on the double gate. Both leaves swing toward local −Z; the sidecars identify the hinge and leaf names, neutral and open angles, clear width, and suggested box dimensions.

The clips move visuals only. For gameplay, implement an interaction and persistent open/closed state. Attach a kinematic box to each `leaf_local_*` node, keep the posts static, and use the gate swing for any obstruction check. Do not generate a single static collider across the opening. The sidecar boxes are suggestions: tune them against player or vehicle clearance in the game. Fixed fences likewise need the game's usual static collision. A generic viewer may not expose model animation controls.

[See open and closed gates](Fence-Gates-Open-Closed.jpg) · [See six mounted fence styles](Fence-Styles-In-Place.jpg)
