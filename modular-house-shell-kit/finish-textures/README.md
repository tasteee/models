# House shell finishes

These are fourteen original, subtly stylized finish slots. The palette swatch sheet shows a 2 m × 2 m repeat for every material. The default is sage clapboard, spruce shingles, warm painted drywall, and honey oak. Brick siding and limestone-tone ceramic floor tile are options, not new geometry.

| Texture convention | Setting |
| --- | --- |
| Physical repeat | 1 meter per U unit along the boards/courses; 1 meter per V unit across them |
| Pixel storage | RGB PNG; pigment maps are sRGB, normal maps are linear |
| UV wrapping | glTF repeat, S and T; no clipping or transform needed |
| Normals | glTF / OpenGL tangent-space; green channel points along +V |
| Roughness and metalness | Scalar PBR values, zero metalness on all fourteen |
| Model-specific light/AO | None baked; only material pigments and limited finish-joint contrast |
| Mappable finishes | Siding, interior, edge, roof, roof-under, trim, soffit, ridge, floor, ceiling, slab-edge, foundation, siding-brick, floor-tile |

For seamless runs across modular pieces, preserve the same metric UV datum and direction. For example, wall U can use a continuous horizontal world coordinate and V can use the actual height; phased copies of 0.25 m or 0.5 m are possible, but will not align with independently reset side-by-side modules unless the neighboring piece agrees. Oak planks run along U; shingles/clapboards also run along U.

The Blender loader in the parent folder, `finishes.py`, embeds the original PNG bytes in the .blend and exports supported glTF texture slots. It does not override model geometry, bind any arbitrary existing UV convention, or add a game-side finish picker. Keep its returned stable `finish-*` names.

Regenerate images with `python finish-textures/generate.py` from the house shell source directory (NumPy and Pillow). For audit, `blender -b --python finish-textures/export_audit.py` exports swatches to a temporary GLB and checks material PBR factors, PNG buffer views, normal links, packed source, and repeat sampling. `export-audit.json` records the last result.
