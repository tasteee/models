"""Packed image-based architectural finishes for the Comanche modular house shells.

Use mesh UVs in meters (one U/V unit per meter). All 14 image pairs are periodic in
both axes; each material has a dedicated named glTF slot. create_materials(...) may
be called from any Blender document, with an optional alternate texture directory.
"""
from pathlib import Path
import json
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    import bpy

_ASSET_FOLDER = Path(__file__).resolve().with_name('finish-textures')
FINISH_INFO = json.loads((_ASSET_FOLDER/'finishes-info.json').read_text(encoding='utf-8'))
INFO = FINISH_INFO
FINISH_KEYS = tuple(FINISH_INFO)
_DEFAULT_SWATCHES = {
    'siding': (191,195,178), 'interior': (222,211,190), 'edge': (222,223,211),
    'roof': (91,109,94), 'roof-under': (156,159,144), 'trim': (222,223,210),
    'soffit': (212,214,201), 'ridge': (81,99,85), 'floor': (184,143,92),
    'ceiling': (227,224,210), 'slab-edge': (167,162,147), 'foundation': (161,158,142),
    'siding-brick': (163,106,89), 'floor-tile': (190,182,166),
}

def _linear(n: float) -> float:
    a = n / 255.
    return a / 12.92 if a <= 0.04045 else ((a + 0.055) / 1.055) ** 2.4

def create_materials(workdir: Path) -> dict[str, 'bpy.types.Material']:
    import bpy
    workdir = Path(workdir)
    candidates = [workdir/'finish-textures', workdir, _ASSET_FOLDER]
    directory = next(x for x in candidates if (x/'finishes-info.json').exists())
    materials = {}
    for key, info in FINISH_INFO.items():
        label = 'finish-' + key
        mat = bpy.data.materials.get(label) or bpy.data.materials.new(label)
        mat.diffuse_color = (*[_linear(x) for x in _DEFAULT_SWATCHES[key]], 1.)
        mat.use_nodes = True
        mat.use_backface_culling = False
        mat['finish_slot'] = key
        mat['finish_label'] = info['label']
        mat['tile_meters'] = info['tile_meters']
        mat['periodic_uv'] = True
        tree = mat.node_tree
        tree.nodes.clear()
        out = tree.nodes.new('ShaderNodeOutputMaterial')
        bsdf = tree.nodes.new('ShaderNodeBsdfPrincipled')
        uv = tree.nodes.new('ShaderNodeTexCoord')
        uv.name = 'Metric UVs (1 unit = 1 meter)'
        uv.location = (-630, 60)
        out.location = (420,120)
        bsdf.location = (90,120)
        bsdf.inputs['Base Color'].default_value = mat.diffuse_color
        bsdf.inputs['Roughness'].default_value = info['roughness']
        bsdf.inputs['Metallic'].default_value = info['metallic']
        tree.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
        def texture(role, which, space, pin):
            path = (directory/info[which]).resolve()
            if not path.is_file():
                raise FileNotFoundError(f'{label}: missing {path.name}')
            image = bpy.data.images.load(str(path), check_existing=True)
            image.colorspace_settings.name = space
            if not image.packed_file:
                image.pack()
            node = tree.nodes.new('ShaderNodeTexImage')
            node.name = node.label = role
            node.image = image
            node.extension = 'REPEAT'
            node.interpolation = 'Linear'
            node.location = pin
            tree.links.new(uv.outputs['UV'], node.inputs['Vector'])
            return node
        pigment = texture('Seamless pigment map', 'base_color', 'sRGB', (-360, 180))
        tree.links.new(pigment.outputs['Color'], bsdf.inputs['Base Color'])
        if info['normal']:
            tex = texture('Seamless OpenGL tangent normal', 'normal', 'Non-Color', (-360,-140))
            normal = tree.nodes.new('ShaderNodeNormalMap')
            normal.location = (-115,-135)
            normal.space = 'TANGENT'
            normal.inputs['Strength'].default_value = info['normal_strength']
            tree.links.new(tex.outputs['Color'], normal.inputs['Color'])
            tree.links.new(normal.outputs['Normal'], bsdf.inputs['Normal'])
        materials[key] = mat
    return materials
