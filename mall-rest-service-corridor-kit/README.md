# Mall Service Corridor

Generic small-town shopping mall game art. No real businesses or people are represented. Measurements in meters; glTF +Y up, +Z front. All GLBs are static game art and do not include software, behavior, playback or animations.

- **Stockroom door with separate hinged leaf**: Centered floor datum, 36 × 84 inch rough opening and independent static 90-degree-open leaf.
- **Retail stock roll cage**: Wheeled open-front cage, complete vertical and horizontal wire lattice and a real bottom platform.
- **Mall custodial service cart**: Utility cart with four casters, supported wringer and two supplies, cart handle and braced broom.
- **Fictional service door label set**: Three generic small back-of-house signs with soft-edged wear flecks and screws.

Door leaf parents to a separate exported Service_Door_Hinge node so it can rotate as a group about its local vertical pivot; default pose is 90° inwards. Frame and leaf are static unless the game supplies animation and collision. Place the cart and cage from the floor center, and the tenant labels from the wall-center datum.

[Measured placement checks](placement-proof.json)

![Editable scene preview](Mall-Service-Corridor-Assembled.jpg)
