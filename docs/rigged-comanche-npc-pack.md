# Comanche rigged enemies and townspeople

Eight original mid-poly game characters, each authored as a stand-alone skinned GLB. The infantry character is a fictional antagonist in period-inspired clothing; there are no weapon assets in this pack. Existing models and the game itself are unchanged.

| Character | Role | Model |
| --- | --- | --- |
| [Graycoat Infantry Enemy](../npc-graycoat-infantry-kit/README.md) | Enemy | Fictional enemy in a period-inspired confederate uniform, no weapon included |
| [Wooden Nutcracker Enemy](../npc-wooden-nutcracker-kit/README.md) | Enemy | Painted wooden holiday soldier with a rigid-looking built-in motion set |
| [Christmas Elf Enemy](../npc-christmas-elf-kit/README.md) | Enemy | Long-eared holiday troublemaker with pointed shoes and a flexible skinned silhouette |
| [Abominable Snowman Enemy](../npc-abominable-snowman-kit/README.md) | Enemy | Broad creature silhouette, snowy fur, and long jointed arms |
| [Townsperson: Trans Woman](../npc-town-trans-woman-kit/README.md) | Civilian | Adult resident with tintable hair, skin, eyes and streetwear |
| [Townsperson: Trans Man](../npc-town-trans-man-kit/README.md) | Civilian | Adult resident with independently styled hair, skin, eyes and layers |
| [Townsperson: Glamorous Woman](../npc-town-glamorous-woman-kit/README.md) | Civilian | Adult resident with dress, jacket, jewelry and styled hair |
| [Townsperson: Librarian](../npc-town-librarian-kit/README.md) | Civilian | Adult resident with glasses, fitted layers and independently tinted features |

## Using the character assets

Each primary GLB embeds the shared 19-bone naming convention and in-place **Idle**, **Walk**, and **Run**. Mesh proportions differ intentionally, so retarget animation by bone/role rather than copying raw world-space joint locations. Engines still need movement, hit detection, animation state, and AI.

For appearance, use the [NPC appearance contract](npc-appearance.md). The four civilians expose independent base skin, hair, and iris material slots and tintable outfit pieces. Skin and eye color are data, not separate GLB files. The GLBs include one fitted default outfit; unrestricted wardrobe interchange is not verified. Editable sources may include alternate hairstyles.

See the [exported skin and animation audit](npc-rig-fit-proof.json).
