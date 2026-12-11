# Low-Poly Robotics Workshop

Low-poly robotics workshop pieces: an industrial robot arm, a half-built humanoid robot on a stand, a 3D printer with a spool, a soldering bench with a magnifier lamp, an oscilloscope cart, a small parts drawer cabinet, a robot charging dock, a drone test cage, a hydraulic scissor lift table, a robot dog prototype and a wire spool rack. In this set: Industrial Robot Arm (RW-RA), Half-Built Humanoid Robot on Stand (RW-HB), 3D Printer with Spool (RW-3P), Soldering Bench with Magnifier Lamp (RW-SB), Oscilloscope Cart (RW-OC), Small Parts Drawer Cabinet (RW-PD), Robot Charging Dock (RW-CD), Drone Test Cage (RW-DC), Hydraulic Scissor Lift Table (RW-LT), Robot Dog Prototype (RW-RD), Wire Spool Rack (RW-WS). The main models are about 1,924 to 6,176 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the 3D printer is tabletop size. The front faces +Z. The robot arm is a nested chain (Turret > Upper arm > Forearm > Wrist) turning about Y then bending about X; the 3D printer spool and the two spool-rack rows spin about X; the soldering lamp arm swings about Y with its Lights and Glass nodes nested inside; the drone cage door swings about Y and its four propellers spin about Y; the robot dog legs swing about X at the hips. Lit displays and LEDs are Glow nodes, the oscilloscope, teach pendant and printer displays are Screen nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Robotics-Workshop-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
