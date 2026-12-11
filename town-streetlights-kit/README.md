# Streetlights

Three original low-poly light fixtures with named emitter locators: extra-long swept highway LED, painted fluted downtown acorn, and industrial caged alley bulkhead. The previous cobra, box lantern and gooseneck models are unchanged.

| Fixture | Mounting origin | Exact light locator | Exact emissive material |
| --- | --- | --- | --- |
| Swept highway LED | Ground center; +X along arm | Light_Highway_Head | Roadlight_Highway_Emission |
| Downtown acorn | Ground center | Light_Downtown_Acorn | Roadlight_Downtown_Emission |
| Alley bulkhead | Center against wall; +Z outward | Light_Alley_Bulkhead | Roadlight_Alley_Emission |

Each locator is a standard empty GLB node with a suggested downward local vector [0,-1,0]. These are deliberate game-controlled locators rather than built-in KHR punctual lights. For example, a game can place its own downward area, spot or point approximations there and toggle them alongside the independently named glow surface. The mesh files default to off; the assembled and detail JPEGs use a temporary emissive-look preview. No baked light throw or lighting behavior ships in these geometry assets.

![Highway, downtown and alley fixture group](Streetlights-Assembled.jpg)

![Acorn globe and wall bulkhead in the illustrative emissive preview](Streetlights-Acorn-and-Alley.jpg)
