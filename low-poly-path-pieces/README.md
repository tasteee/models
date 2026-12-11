# Low-Poly Path Pieces

10 modular path pieces: dirt, gravel and flagstone paths, plus stepping stones and log-round steps. Built **low-poly** with flat shading.

## How the pieces snap

- Straight, curve, end and run pieces are **1.2 m wide**. Their origin is the **centre of the entry edge**, and they run along **+Z**.
- Straight pieces, the stepping-stone run and the log-round steps are **2 m** long: the exit edge is at (0, 0, 2).
- Curves turn 90 degrees on a 2 m centre radius: the exit edge centre is at (2, 0, 2), heading **+X**. Rotate the piece 180 degrees about Y for a left turn.
- The dirt end is 1 m long with a rounded tip, to close a path.
- The single stepping stone and stepping slab have their origin at their centre.

Path surfaces are thin (top about 2 cm above grade) with edges that dip just below grade, so they lay over flat or gently rolling terrain. The entry and exit edges are straight and share one height profile, so pieces line up without seams. Each piece has two lighter LODs (`-lod1`, `-lod2`); LODs drop the gravel pebbles and some grid rows. `catalog.json` indexes the files and `Low-Poly-Path-Pieces-all-10.jpg` shows the whole set.

Materials are flat colours named `Dirt`, `Gravel bed`, `Pebble light`, `Pebble dark`, `Pebble warm`, `Stone`, `Stone top`, `Bark`, `End grain` and `Heartwood`, so they can be recoloured by material name in three.js. Every sidecar is tagged `low-poly` and `claude`.

Built procedurally in Blender through the CLI-Anything Blender harness.
