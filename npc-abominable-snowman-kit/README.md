# Abominable Snowman

An original bulky snowy adversary with heavy fur silhouette, glacial face, oversized blue fists and long hands. Includes rigged Idle, Walk, and Run loops.

![Character portrait](Abominable-Snowman-Assembled.jpg)

## Runtime handoff

Independently exported as one skinned render mesh with one 19-joint armature and no external files. It uses glTF meters, +Y up, +Z forward, and actor ground centered at rest-pose sole height. Animation assets are in-place: drive translation in the game controller. The shared canonical skeleton includes hips, spine, chest, neck, head, and a full left/right arm and leg chain. No gameplay collision, combat, spawning, weapon, or AI exists in the asset. The editable Blender file retains the sculpted pieces, bind groups, and named NLA tracks.

| Clip | Duration (s) |
|---|---:|
| Idle | 2.03 |
| Walk | 3.83 |
| Run | 5.13 |

## Runtime colors

The semantic color groups are in the model sidecar at `extensions.npc_rig.color_slots`. The slots list material names, their GLB-local indices, and authored base-color factors. Change the listed material colors on a material clone for each actor, not the global shared material. The iris tint excludes the pupil and glint.

8,972 triangles. Independently validated with one embedded skin, normalized joint weights, nonzero animation and usable endpoints.
