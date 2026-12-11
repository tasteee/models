# Living Room Electronics

Standalone period-inspired game-art models, not historical reproductions of particular brands or spaces. Coordinates are meters, glTF +Y up, +Z front.

- **Late CRT television**: Deep charcoal case with brushed silver bezel, curved 4:3 screen, vents and AV input details.
- **Early widescreen LCD television**: Glossy early widescreen LCD with a heavy pedestal, thick bezel and standby indicator.
- **Tray-loading DVD player**: Slim charcoal deck with closed disc tray, green readout and front transport keys.
- **TV and DVD remote pair**: Two different handheld IR remotes with visibly distinct button clusters.
- **Wired game controller and coiled cable**: Generic gamepad with a connected continuous two-turn cable and USB plug.

## Screen customization

Each television has a standalone UV-mapped screen surface and a dedicated material. Replace the material or supply image/video to its UV map in your own game. Video decoding, screen state and runtime lighting are not included.

| Television | Screen mesh | Material |
|---|---|---|
| CRT | CRT_SCREEN_SURFACE | EraCRT_Screen |
| LCD | LCD_SCREEN_SURFACE | EraLCD_Screen |

The editable source has a composed demo and named placement anchors. Studio context geometry is not exported in any standalone GLB.

![Assembly preview](Living-Room-Electronics-Assembled.jpg)
