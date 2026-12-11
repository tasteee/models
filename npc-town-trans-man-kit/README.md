# Eli · Adult Trans Man Townsperson

Original adult trans man civilian NPC with short textured hair, a sage short-sleeve work shirt, chinos and blue-gray sneakers. Uses the canonical 19-joint humanoid rig and embedded Idle, Walk, and Run loops. Hair, visible skin, irises, and outfit colors use isolated material slots.

![Default outfit and hair](Town-Man-Assembled.jpg)

## Runtime handoff

GLB uses meters, +Y up and +Z forward. Each shoe sole sits at ground Y=0 in the bind pose. Animation is in-place; drive walking translation in the game controller. Hair and facial accessories use head-mounted seats. Gameplay collision, wardrobe swapping and any live facial animation are not included. The complete authored outfit is already fitted to this one character.

| Clip | Duration |
| --- | ---: |
| Idle | 2.03 s |
| Walk | 3.83 s |
| Run | 5.13 s |

## Runtime color customization

Read stable names from `extensions.npc_rig.color_slots` in the sidecar. Clone matched materials for this one actor before changing their base colors; do not mutate registry-shared material instances. Material indices here are local to this GLB only. Characters can be individually recolored without creating more geometry or exports.

| Slot | Exported material |
| --- | --- |
| `hair_color` | `Hair_BaseTint` |
| `skin-color` | `Skin_BaseTint` |
| `iris-color` | `Eyes_IrisTint` |
| `top-color` | `Outfit_ShirtTint` |
| `jacket-color` | `Outfit_PrimaryTint` |
| `bottom-color` | `Pants_PrimaryTint` |
| `shoes-color` | `Shoes_PrimaryTint` |

Hair color excludes the brows; skin color changes visible exposed skin on face, eyelids, ears, neck, arms, hands, and fingers but does not recolor lips or hair. Iris color excludes the pupil, eye rims, and sclera. Outfit trim, laces, and soles have their own materials rather than being recolored unintentionally.

![Facial art](Town-Man-Face.jpg)

The **short brushed-back taper** is an alternative editable mesh called `Hair_Alternate` in the Blender file. Unhide the named alternate collection, hide `Hair_Main`, and export the new combination if desired. The first GLB contains only the default hair silhouette. Independently authored hair swaps are possible on this same head rig after export; no arbitrary wardrobe compatibility is implied.

![Optional alternate hairstyle authored in Blender](Town-Man-Alternate-Hair.jpg)

11,371 triangles across 6 skin meshes and one shared 19-joint skin. Checked normalized joint weights, model dimensions, animation tracks and semantic material isolation.
