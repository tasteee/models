# Front Entry Details

Five original, low-poly home entry props: a complete aluminum screen-door/frame assembly, a glazed storm-door/frame assembly, brass doorbell, painted address plaque, and wrought-iron boot scraper. The existing [standalone wood screen leaf](../door-leaves/door-leaf-screen.glb) remains a separate alternative.

Both complete doors fit the project's generic **38 × 84 in** rough opening in the closed state. Origin is at finished threshold center; +Z points toward the porch. `Fixed_Jamb` remains stationary. Rotate `HingePivot` around its local Y axis to carry the `Swinging_Leaf` child out toward the porch (negative Y-axis rotation in glTF). The packed alpha screen and clear tinted glazing don't close the visual aperture. Colliders and operating behavior are intentionally not baked; the leaf and jamb can be given separate runtime colliders. These are game-fit dimensions, not field measurements or a code compliance claim.

The doorbell and address plaque mount at their rear center, flush against a wall. The boot scraper's origin sits on the floor. The plaque illustration is a generic example, not a replica of a named residence. The editable Blender file opens on a demo porch, with a separate edit scene per model and its grid texture packed.

![Front entry models](Front-Entries-Assembled.jpg)
