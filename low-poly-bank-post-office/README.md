# Low-Poly Bank and Post Office

Low-poly bank and post office pieces: a bank teller counter with glass partitions, a round bank vault door, an ATM machine, a deposit slip writing stand, a safe deposit box wall, a post office box wall, a post office parcel counter, a mail sorting pigeonhole cabinet, a canvas mail hamper cart, a blue street collection mailbox and a bank rate board. In this set: Bank Teller Counter (BK-TC), Round Bank Vault Door (BK-VD), ATM Machine (BK-AT), Deposit Slip Writing Stand (BK-DS), Safe Deposit Box Wall (BK-SD), Post Office Box Wall (BK-PO), Post Office Parcel Counter (BK-PC), Mail Sorting Pigeonhole Cabinet (BK-SC), Canvas Mail Hamper Cart (BK-HC), Blue Street Collection Mailbox (BK-MB), Bank Rate Board (BK-RB). The main models are about 656 to 11,436 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Teller glass is a node named Glass, the ATM, scale and rate board displays a node named Screen and the ATM header and card reader a node named Glow. The vault door swings on its side hinge and its wheel spins (the Wheel node is a child of the Door node, so it swings with the door), the open safe deposit box door swings, and the mailbox chute pulls down.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bank-and-Post-Office-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
