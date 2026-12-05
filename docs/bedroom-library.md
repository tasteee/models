# Bedroom Library

Project dimensions, not retail tolerances. Feet sit on glTF Y=0; +Y up, +Z toward the foot/front. A bed deck and bedding kit use a planar centered anchor at the mattress underside, with no rotation or rescaling needed when footprints match. The modeled queen deck is 0.345 m above the frame floor pivot. Duvet, mattress, sheet, pillows, and furniture drawers are independent geometry, not game animations or colliders.

| Footprint | Nominal width × length (m) |
| --- | --- |
| Twin | 0.965 × 1.905 |
| Full | 1.372 × 1.905 |
| Queen | 1.524 × 2.032 |
| King | 1.930 × 2.032 |

## Checklist


**Fit contract first.** Agree on shared project mattress footprints (twin, full, queen and king) before modeling. Lay out the floor pivot, mattress plane and headboard direction once; then verify these in actual exports. Treat frame, mattress, pillows, duvet and accessories as separable geometry wherever swapping matters. Bedding models declare exactly which footprints they fit. Downscaled queen bedding is not automatically a twin fit. Furniture fronts and storage parts can have meaningful pivots without pretending drawers are playable yet.

The first released set is a Shaker queen platform, fitted queen bedding, a two-drawer nightstand, and a six-drawer dresser. See the [first room fit check](bedroom-fit-study.jpg). A compact twin proxy is a private fit study, not a released bed model.

### Bed frames (10)
- [x] BDF-01 · Low Shaker platform. Straight timber rails, visible headboard stiles, everyday queen.
- [x] BDF-02 · Upholstered wingback. Raised curved side wings and a fabric apron, queen.
- [x] BDF-03 · Brass spindle. Narrow metal tubes and arched head and foot, full.
- [x] BDF-04 · Captains' bed. Box plinth with independent side drawers, twin.
- [x] BDF-05 · Floating platform. Wide planar footprint with recessed plinth, king.
- [x] BDF-06 · Four-poster. Continuous upper rails and slender support posts, queen.
- [x] BDF-07 · Sleigh bed. Curved ends, raised footboard, dark traditional wood, queen.
- [x] BDF-08 · Daybed. Three-sided rails, narrow room fit, twin.
- [x] BDF-09 · Iron farmhouse. Open flat profile, simple bars and taller legs, full.
- [x] BDF-10 · Low rattan headboard. Fan-shaped weave, solid perimeter and timber frame, queen.

### Nightstands (10)
- [x] NS-01 · Shaker two-drawer. Plain faces and conventional bedside height.
- [ ] NS-02 · Floating single drawer. Wall mount, no floor legs.
- [ ] NS-03 · Open cube. Thick opening and flat lamp surface.
- [ ] NS-04 · Drum cabinet. Oval enclosure, curved front and small recessed toe.
- [ ] NS-05 · Telephone table. Narrow footprint, open lower shelf, slim turned feet.
- [ ] NS-06 · Wicker-basket stand. Separate removable basket, open frame.
- [ ] NS-07 · Three-tier round shelf. Three usable circular surfaces and metal uprights.
- [ ] NS-08 · Spindle-leg one drawer. Tapered legs, compact upper case.
- [ ] NS-09 · Tall pedestal cabinet. Tall door and recessed base.
- [ ] NS-10 · Vintage waterfall bedside. Rounded continuous front edge and two stepped pulls.

### Dressers and chests (10)
- [x] DR-01 · Shaker six-drawer. Wide low dresser and two banks of three.
- [ ] DR-02 · Tall five-drawer chest. Narrow footprint and increasing drawer depth.
- [ ] DR-03 · Mid-century tapered-leg dresser. Asymmetric fronts and long open underside.
- [ ] DR-04 · Waterfall dresser. Continuous rounded top edge, period pulls.
- [ ] DR-05 · Lingerie chest. Extra narrow vertical stack for a tight corner.
- [ ] DR-06 · Enameled steel utility chest. Rolled sheet edges and label pulls.
- [ ] DR-07 · Farmhouse bureau. Chunky trim, small upper drawers and wide bottom drawers.
- [ ] DR-08 · Campaign chest. Two visually distinct stacked sections and inset metal hardware.
- [ ] DR-09 · Cane-front triple dresser. Distinct three-bay layout and textured inserts.
- [ ] DR-10 · Low window-height dresser. Shallow enough for a low sill, deep blanket drawers.

### Bedding shapes (10)
- [x] BD-01 · Made everyday duvet. Even coverage and clean turned-back hem.
- [ ] BD-02 · Patchwork quilt. Thin layered edge, stitched original blocks and neat corners.
- [ ] BD-03 · Rumpled linen. Uneven folds and one lifted side; no simulated cloth.
- [ ] BD-04 · Hotel tuck. Tight corners, exposed sheet band, crisp folded top edge.
- [ ] BD-05 · Turned-down comforter. Deep fold and separate pillow set.
- [ ] BD-06 · Bare fitted mattress. Visible mattress side and shaped fitted-sheet corners.
- [ ] BD-07 · Chenille bedspread. Long skirt profile with soft corner drop.
- [ ] BD-08 · Layered guest bed. Separate folded foot blanket and grouped pillows.
- [ ] BD-09 · Narrow twin coverlet. Short side drops for rails and a tight wall fit.
- [ ] BD-10 · Pulled-aside duvet. Off-center bundle with deliberately exposed mattress.

**Art and publishing:** Keep the handcrafted mid-poly look, believable scale, and ten genuinely different silhouettes per family. Aim for an everyday mix: modest, traditional, vintage, a little contemporary, and a few more distinctive pieces. Publish each verified family in one flat folder with individual GLBs, WebPs, full metadata, lineup, and catalog. Preserve Blender sources and iterations privately. Check actual placement and clearances; distinguish measured placement, movable geometry, and runtime interaction.
