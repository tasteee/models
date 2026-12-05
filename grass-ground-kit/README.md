# Grass Ground Kit

Eight stylized 3D pieces to turn a road-and-snow map into patchy lawn, meadow, and verge. Each model has its own GLB, thumbnail, and metadata. The example scene is a placement study, not a playable map or a merged game asset.

![Grass Ground Kit](Grass-Ground-Kit.jpg)

## Start with the surface, then add height

1. **Swap the surface where you want grass.** Apply the [seamless turf albedo](grass-turf-albedo.png) to your existing terrain at one repeat per **2 × 2 m**, or snap the 2 m turf model edge-to-edge on flat ground. Its top is at the pivot and its 2 mm skirt sits below. The turf model is a finish only, not a walkable collider. If snow is geometry rather than a material, remove or mask the snow where you want a clear lawn. Don't stack the turf finish in the same plane as an existing render face.
2. **Scatter short grass on top.** Use the mown lawn patch around homes. Rotate copies or change density a little to avoid a grid. The worn patch leaves its center mostly clear.
3. **Build up toward the edges.** The verge strip has a sparse side along local −X; face that toward a curb or path. Use mixed wild grass or dry seed heads at shoulders, and the tall meadow clump in thicker pockets.
4. **Break up the thaw line.** Place sparse tufts where you want blades to poke out of snow. The blade-only GLBs have grade-level pivots with slightly sunken roots, no ground underneath and no player colliders.

Use repeated instances of the same grass mesh for large areas. On uneven ground, apply the texture to the actual terrain and place smaller clumps at the local surface rather than laying down flat turf tiles. Wind and density-based rendering distance are not included in the GLBs.

[Roadside and snow-edge test](Grass-Roadside-Test.jpg) · [Low camera close-up](Grass-Ground-Closeup.jpg)
