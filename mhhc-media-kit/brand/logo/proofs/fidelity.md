# Native-size fidelity

Compare the resvg alpha channel with the corrected PNG in assets/MHHC_Standard.
Silhouette differences count pixels that cross alpha 128, divided by the full canvas.
Any change includes antialiasing. Mean error is the average absolute alpha difference divided by 255.
The difference images show error as light pixels on black. Overlays average the silhouettes on white.

| Master | Reference | Pixels | Silhouette | Any change | Mean error |
|---|---|---|---|---|---|
| logo-full | MHHC_Logo_Black_Transparent.png | 2048 × 2048 | 0.343% | 11.614% | 1.189% |
| logo-horizontal | Revised_MHHC_Banner_Black.png | 2000 × 600 | 0.726% | 15.043% | 1.799% |
| mark | MHHC_Logo_Asset.png | 2000 × 2000 | 0.438% | 16.650% | 2.120% |

Potrace 1.16 traced the alpha mask. SVGO 4.1.0 flattened paths. The exports use solid ink in place of variable raster greys. White copies share the same paths.
See [visual review and sizes](../logo-usage-specs.md) for the verdict on these masters.
