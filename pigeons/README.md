# Pigeons Collection

1 rigged, animated pigeons model. Each is one GLB with a skinned armature, six clips and a feather-textured coat that takes many colors and patterns without a second file.

| Model | Default coat | Coats | Clips | Size (W × H × L) | Triangles |
| --- | --- | --- | --- | --- | --- |
| Pigeon | Blue bar (wild rock pigeon) | 7 | eat, fly, idle, jump, run, walk | 0.118 × 0.269 × 0.367 m | 13,728 |

## Rig and clips

Meter units, +Y up, the bird faces +Z and stands on y = 0 at the origin. The armature has a root, pelvis, spine, chest, neck, head, two tail bones, three bones per leg (`thigh`, `shin`, `foot`) and three per wing (`wing1`, `wing2`, `wing3`; `.L` is +X). The wings rest folded along the body and swing out to full span in `fly` and `jump`. Up to four bone weights per vertex. The eyes, beak and cere ride on the head bone.

- **idle**: standing, breathing, quick head turns, tail flick.
- **walk**: walk in place with the pigeon head bob.
- **run**: quick trot with wings slightly out.
- **jump**: crouch, hop with two wing beats, land (not looping).
- **fly**: wing beats with legs tucked, in place; raise the root for flight.
- **eat**: leaning forward and pecking the ground.

All clips play in place at 30 fps, so the game moves the root. `idle`, `walk`, `run`, `fly`, `eat` loop seamlessly; `jump` plays once and ends in the standing pose. Each sidecar lists the clips under `animations` and the bone names under `extensions.rig`. In three.js, play them with `AnimationMixer` on the loaded scene.

## Coats: colors, feathers and patterns

The feathers live on the material `coat`. The eyes (`iris`, `pupil`, `sclera`) and `nose` are separate materials, so a coat change never recolors them. On birds `nose` is the cere, and the beak and feet have their own materials `beak` and `feet`. There are two ways to change a coat:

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

`pigeons-coats.jpg` shows every preset.

## Files

Per model: `<slug>.glb` (with the default coat embedded), `<slug>-lod1.glb` (about 55% of the triangles), `<slug>-lod2.glb` (about 28%), `<slug>.webp`, `<slug>.metadata.json` (asset-kit record, schema v1), the coat masks and one coat texture per preset. `pigeons-all-1.jpg` shows each model with poses from its clips. `catalog.json` indexes the files for the viewer.

## Validation

Every package passes the asset kit `validate.py` and every sidecar passes `docs/published-asset.schema.json`. Every GLB loads in three.js, and each clip is played to check that it moves the skinned mesh and that the jump leaves the ground. All GLBs go through the glTF-Transform optimize pass (welded, 14-bit UVs) and need no decoder. LODs keep the full rig and clips.

Built procedurally in Blender through the CLI-Anything Blender harness.
