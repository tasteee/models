# NPC appearance: one mesh per shape, not per color

Each model contains the same canonical **19 bone names**, with different fitted rests as needed. GLB coordinates are +Y up and +Z forward; assets are in meters, aligned to ground under the soles. Idle, Walk, and Run are local, in-place cycles that each start at t=0. Drive movement, gameplay collision, AI and animation states in the game; the files do not include those systems.

## Color and save data

Read the per-character sidecar at `extensions.appearanceProfile`. It maps stable gameplay slots to the **actual GLB material names**, with linked shade multipliers only where the original art uses a separate highlight or accent.

- **Hair:** set `hair` on an instance. It does not select a different haircut or recolor brows. The adult townspeople each have an independently editable, weighted hair mesh. The GLB contains their fitted default hairstyle; alternate head shapes/styles supplied in Blender sources are not automatically enabled in the game.
- **Skin:** set `skin`. It affects exposed skin and listed linked shades. The hair, whites, pupils, and clothing don't share this material.
- **Eyes:** set `iris`, not the whites, pupils, or highlights.
- **Clothes:** select a key from that NPC's `outfitColors`, such as `jacket`, `bottom`, `dress` or `shoes`. Do not assume every uniform has identical outfit keys. The base GLB outfit is fitted to its body and rig. Pattern textures can replace the color map when UVs allow; there are no pattern variants packaged here.

Store 6-digit **sRGB hex** in saves. Example (replace `assetId` with the metadata’s stable ID and choose outfit keys the model actually exposes):

```json
{
  "version": 1,
  "assetId": "stable-asset-id-from-metadata",
  "colors": {
    "hair": "#713C29",
    "skin": "#AD795B",
    "iris": "#4D6553"
  },
  "outfitColors": { "jacket": "#395849" }
}
```

Use [the mapping helper](npc-appearance-runtime.mjs) to convert those values to linear RGB by **material name**. Before applying an override, clone that material for the NPC instance; leave other actors' shared material instances alone. Keep alpha, roughness, normal maps, and all non-color channels. Missing overrides leave the exported colors intact.

## When to make more geometry

A different shirt color or print is appearance data. A new collar shape, a jacket cut, or a different hairstyle needs a new mesh. For runtime wardrobe swapping later, author each garment against a compatible body's rest dimensions, use the same bone roles and validated weights, and hide only the corresponding body regions beneath the garment if needed. Test swaps while bent, walking, and running, not only in a standing pose. Do not promise that any garment fits all proportions just because the characters share bone names. When true mesh swaps ship, record the stable `garmentId` and `hairStyleId` along with the chosen colors and pattern IDs.

No wardrobe swapping, save integration, enemy AI or game collision behavior has been wired into the game as part of this art release.
