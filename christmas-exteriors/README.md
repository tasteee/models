# Christmas Exteriors

Ten stylized mid-poly props for decorating a house, storefront, porch, or front yard. Start with the [Christmas Starter collection](../christmas-starter/) for the original tree, candy cane, and three C9 modules. See the [Christmas Library](../docs/christmas-library.md) for what's done and what to build next.

![Christmas Exteriors contact sheet](Christmas-Exteriors.jpg)

## Light strands and placement

| Strand | Nominal reach | Best use |
| --- | --- | --- |
| C9 short | 1 m | Fill short sections between longer C9 runs. Same bulb and wire scale as Christmas Starter. |
| C9 roof pitch | 2 m horizontal, 1 m rise (6:12 pitch) | Follow a roof rake without tilting the bulbs. |
| Warm-white icicle | 1 m | Repeat across fascia; longest individual drops are about 43 cm. |
| Warm-white mini | 2 m | Small porch rails, window heads, and trim; 7.5 cm of sag before bulbs. |

Use `snap_start` and `snap_end` from the GLB or metadata to align runs. In glTF coordinates, +Y is up and the strands run along +X. Straight strands share a level mounting line. The roof-pitch module ends at `[2, 1, 0]`; use end-to-end at the peak with a second copy rotated 180 degrees around +Y to build a descending side. The slope is fixed at 6:12; do not scale it unevenly to match another pitch. The pre-lit garland uses the same level mounting convention and reaches 1.8 m end to end.

The mesh bulbs use emissive material slots, not shadow-casting point lights. No blinking or game snap behavior is embedded.

## Other props

- **Hang:** Cranberry-and-velvet door wreath, with its pivot at the hanging point; pre-lit greenery swag with three bows.
- **Set down:** Three wrapped porch presents and a brass-base window candle with a stylized flame.
- **Plant in the yard:** Warm-white wire reindeer at grade and a lighted star with a below-grade stake.

[See the lighting pieces and some of the decor together on the porch mock-up](Christmas-Porch-Test.jpg).
