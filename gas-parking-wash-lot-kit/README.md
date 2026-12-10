# Gas Parking & Wash Lot Kit

Thirteen period-inspired low-poly pieces for the lot around a convenience store. No equipment works in real life or in-game without separate gameplay implementation.

| Group | Assets |
| --- | --- |
| Service | Dual air/water pedestal, vacuum with integrated waste bin, wash-bay pay station, parked wall hose |
| Wayfinding | Separate entry and exit signs with replaceable artwork |
| Drainage | Open-slot storm grate, round utility cover, curb inlet |
| Pavement | Standard stall, accessible stall, no-parking hatch, back-lot loading hatch |

GLBs use meters, +Y up and +Z front. Grate and utility cover use a flush pavement origin; model an opening in the ground separately if you need visibility beneath the grate. Pavement markings are actual planar color geometry without colliders; place above the rendered ground or use your game's depth bias. Authoring dimensions and pictograms are for game scenery, not a claim about road or accessibility requirements. The layout is illustrative and ships as placement data; no duplicate forecourt pumps or existing curb kit are included.

When laying adjacent standard stalls, the adjacent-bay nodes represent a shared edge. Merge or suppress one of the coincident paint strips before rendering a continuous row, or offset the second stamp to create a double-stripe divider.
