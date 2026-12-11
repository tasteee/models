# Comanche enemy battle animations

Added to the four existing rigged enemies without touching character meshes, arms/legs rig, locomotion, original addition dates, clothes, or townspeople. Includes one battle-ready idle, a flinch, a defeat clip, and two signature attacks per enemy.

| Enemy | Signature clips | Asset pack |
| --- | --- | --- |
| Graycoat Infantry Enemy | Graycoat_ShoulderRush, Graycoat_WideSwing | [Cues](../npc-graycoat-infantry-kit/battle-cues.json) · [GLB](../npc-graycoat-infantry-kit/npc-enemy-graycoat-infantry.glb) |
| Wooden Nutcracker Enemy | Nutcracker_WindupSmash, Nutcracker_SpringKick | [Cues](../npc-wooden-nutcracker-kit/battle-cues.json) · [GLB](../npc-wooden-nutcracker-kit/npc-enemy-wooden-nutcracker.glb) |
| Christmas Elf Enemy | Elf_FeintPounce, Elf_SideHopSwipe | [Cues](../npc-christmas-elf-kit/battle-cues.json) · [GLB](../npc-christmas-elf-kit/npc-enemy-christmas-elf.glb) |
| Abominable Snowman | Yeti_StompRoar, Yeti_OverheadSlam | [Cues](../npc-abominable-snowman-kit/battle-cues.json) · [GLB](../npc-abominable-snowman-kit/npc-abominable-snowman.glb) |

## Playback contract

- All twenty new clips start at local t=0; only Battle_Idle loops. Play the signature animations and flinches as one-shots. Battle_Down ends in a defeat pose and is intended to hold.
- Let the game handle translation, targeting, collisions, and effects. Treat the cue times as synchronization markers, not prewired damage. Advance animation and events together if you change playback rate.
- The three base locomotion clips, first-added dates, materials and meshes are unchanged. See [binary preservation and clip audit](npc-battle-animation-proof.json).
