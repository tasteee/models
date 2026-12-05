# Trout Collection

One rigged, animated trout model. It is one GLB with a skinned armature, five clips and a scale-textured coat that takes many colors and patterns without a second file.

| Model | Default coat | Coats | Clips | Size (W × H × L) | Triangles |
| --- | --- | --- | --- | --- | --- |
| Trout | Rainbow trout | 6 | eat, idle, jump, swim, swim-fast | 0.079 × 0.099 × 0.337 m | 13,728 |

## Rig and clips

Meter units, +Y up, the fish faces +Z with its lowest fin on y = 0 at the origin; raise the root to swim height. The armature has a root, pelvis, spine, chest, neck, head, a four-bone tail (`tail3` carries the tail fin) and fin bones (`fin_pec`, `fin_pel` with `.L` on +X, `fin_dorsal`, `fin_anal`). Up to four bone weights per vertex. The eyes and mouth (material `nose`) ride on the head bone.

- **idle**: hovering, slow sway, fins sculling.
- **swim**: swimming in place, a wave running down the body to the tail.
- **swim-fast**: fast swimming in place with bigger tail beats.
- **jump**: tail kick, leap clear of the water, curl, dive back (in place, not looping).
- **eat**: darts forward and snaps, then drifts back.

All clips play in place at 30 fps, so the game moves the root. `idle`, `swim`, `swim-fast`, `eat` loop seamlessly; `jump` plays once (`jump` ends in the standing pose). Each sidecar lists the clips under `animations` and the bone names under `extensions.rig`. In three.js, play them with `AnimationMixer` on the loaded scene.

## Coats: colors, scales and patterns

The scale colors live on the material `coat`. The eyes (`iris`, `pupil`, `sclera`) and `nose` are separate materials, so a coat change never recolors them. There are two ways to change a coat:

1. **Presets:** each sidecar lists the coats under `variants`. A preset swaps the `coat` base color texture for `<slug>-coat-<preset>.jpg` and sets `iris` and `nose` colors.
2. **Custom colors:** `<slug>-coat-mask-a/b/c.png` hold the pattern layers, three per image (red, green, blue). `extensions.coat` names each channel, lists each preset as a base color plus layers, and gives the compose rule. Any colors work, for example a blue-gray tabby.

```js
// Recolor a coat at runtime from the masks (three.js).
// coat = sidecar.extensions.coat, preset = coat.presets[id]
const composeCoat = async (coat, preset, baseUrl) => {
  const size = coat.texture_size
  const canvas = new OffscreenCanvas(size, size)
  const context = canvas.getContext('2d')
  const masks = {}
  for (const mask of coat.masks) {
    const bitmap = await createImageBitmap(await (await fetch(baseUrl + mask.file)).blob())
    context.drawImage(bitmap, 0, 0)
    const data = context.getImageData(0, 0, size, size).data
    for (const [channel, layer] of Object.entries(mask.channels)) {
      masks[layer] = { data, offset: 'rgb'.indexOf(channel) }
    }
  }
  const hex = (text) => [1, 3, 5].map((i) => parseInt(text.slice(i, i + 2), 16))
  const layers = [...preset.layers, { layer: 'inner-ear', color: '#c9958e', opacity: 0.85 }]
  const out = context.createImageData(size, size)
  const base = hex(preset.base)
  for (let p = 0; p < size * size; p += 1) {
    let color = base
    for (const layer of layers) {
      const mask = masks[layer.layer]
      const amount = (mask.data[p * 4 + mask.offset] / 255) * layer.opacity
      const target = hex(layer.color)
      color = color.map((value, i) => value + (target[i] - value) * amount)
    }
    const shade = masks.shade.data[p * 4 + masks.shade.offset] / 255
    out.data.set([...color.map((value) => value * shade), 255], p * 4)
  }
  context.putImageData(out, 0, 0)
  return canvas
}
```

`trout-coats.jpg` shows every preset.

## Files

Per model: `<slug>.glb` (with the default coat embedded), `<slug>-lod1.glb` (about 55% of the triangles), `<slug>-lod2.glb` (about 28%), `<slug>.webp`, `<slug>.metadata.json` (asset-kit record, schema v1), the coat masks and one coat texture per preset. `trout-all-1.jpg` shows each model with poses from its clips. `catalog.json` indexes the files for the viewer.

## Validation

Every package passes the asset kit `validate.py` and every sidecar passes `docs/published-asset.schema.json`. Every GLB loads in three.js, and each clip is played to check that it moves the skinned mesh and that the jump leaves the ground. All GLBs go through the glTF-Transform optimize pass (welded, 14-bit UVs) and need no decoder. LODs keep the full rig and clips.

Built procedurally in Blender through the CLI-Anything Blender harness.
