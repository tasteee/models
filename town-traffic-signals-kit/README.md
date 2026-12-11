# Traffic Signals

Six original low-poly individual roadside props: cantilever mast, vertical and horizontal signal heads, a pedestrian icon head, short sidemount post, and a decorative button. The models are architectural game art and not roadway engineering guidance or working signals. Existing integrated catalog signal models were preserved.

## Shared mounting examples

The tall pole’s local +X points along the arm; +Y up and +Z toward its decorative traffic face. From its ground-centered origin the arm reaches about 264 in. Its two top-hanger markers sit at local [96,236,0] and [240,236,0] in. In the independent 24 ft road proof the base is 24 in before the near pavement edge, putting both lamps at normal illustrative lane centers (72 and 216 in). The smaller post retains separate pedestrian and decorative button mounts.

## Runtime art controls

Each three-color head has separate nodes for its red, amber, and green faces. Names start with Signal_Vertical_ or Signal_Horizontal_ and end in _Red_Face, _Amber_Face, or _Green_Face. Both styles use the exact materials Signal_Red_Emission, Signal_Amber_Emission and Signal_Green_Emission. Ped_DontWalk_Face has a separate hand material, and Ped_Walk_Face plus Ped_Walk_Icon_Head share their own independently controllable walk material. Exact channel maps are in the per-model sidecars under extensions.emission_control.

GLBs and saved source have emission off. The demonstration JPEGs selectively enable example lens materials; they are illustrations rather than traffic rules or synchronization. No live punctual lights, wiring, controller, collision or switch code is included. Clone shared materials per game instance before applying emissive color/intensity if heads must display independently.

![Mounted modular road signals, illustrative emissive demo](Traffic-Signals-Assembled.jpg)

![Switchable colored lens detail](Signal-Controllable-Lenses.jpg)
