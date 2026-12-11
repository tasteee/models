# Center Court Fountain

Generic mall art in meters. glTF +Y up and +Z front. These files contain geometry and named art datums, not game physics or runtime water.

- **Center court fountain 90-degree basin**: Rotation modular, floor at 0.095 m with continuous ring edge.
- **Tiled fountain seat coping quadrant**: Seat rim 0.458 m; quarter rotates about basin center.
- **Center court independent water disc**: Independently tintable water mesh with motion hook, no runtime simulation.
- **Tarnished fountain-floor coin scatter**: Place origin at true basin bottom, 0.095 m.

![Assembled GLBs](Center-Court-Fountain-Assembled.jpg)

## Assemble a full circle

1. At your chosen fountain center, place four copies of the basin at 90° turns about glTF +Y. Repeat for the coping. Both assets have ground-centered origins and authored height offsets.
2. Place the water disc at the same base origin; its visible surface is already **0.255 m** above it. The independent material and named surface datum are visual hooks only.
3. Raise the coin cluster **0.095 m** from base to floor height. Its individual pieces sit below the water surface.

The exterior tile reaches **2.4505 m** from center; the coping reaches **2.474 m**. The nominal outer diameter with coping is **4.948 m**. See [tested seam and height coordinates](fit-proof.json).
