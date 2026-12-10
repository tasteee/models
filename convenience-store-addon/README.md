# Convenience Store Add-On

Eight low-poly, late-2000s-style props: beige LED register, black POS workstation, keypad swipe reader, button soda vending machine, glass-front snack vending machine, checkout candy rack, countertop roller grill, and glass hot-food display case. Nothing is based on a particular store's measured interior.

- Units are meters in GLB, with +Y up and +Z front. Stand the vending machines on the floor; the other six props mount on a countertop.
- The snack machine, candy rack, roller grill, and hot-food case provide placement markers for separate product meshes. No brand art or products are baked in. Graphic materials have UVs for signs and screens. The machines are stationary; there is no vending, heat, or payment behavior.
- Vending machines include simple box-collider metadata. Countertop props use their supporting counter's collision for the sample walking route.
- The layout combines this release with the previous [Store Interior Kit](../store-interior-kit), reusing its 36 in counter and drink cooler. The test is standalone, not in the game.
- Each primary model carries `low-poly` and `ChatGPT`.
