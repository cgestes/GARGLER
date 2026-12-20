# GARGLER / MODUL.ARCORE panel study

The fabrication release is in [PanelFab](../PanelFab/README.md). This folder
preserves the approved concept, before manufacturing clearance adjustments.

**Order is a phase.** A front-panel proposal extending the approved December
2026 *Blanks de dingue* studies: black, copper, gold and ivory; condensed type;
industrial illustration combined with flowing vector geometry.

The sixteen existing LEDs become a feedback chamber with the loop switch at
its centre. Four output columns retain the original portamento / attenuation /
output layout. All functional legends remain legible on a quiet background.
The circuit remains credited to TOIL.

Open **gargler-modularcore.html** in a browser. It is self-contained and works
offline. Compare the fitted concept with the bare artwork, inspect the hole
map, or enable illustrative LED motion. Downloads are embedded in the page.

## Geometry

- Outline and all 39 holes are read directly from
  `../GerberFiles/Gerber_Panel_HP.zip` by `generate-panel.py`.
- Outline: 81.03981 × 128.49974 mm, nominally 16 HP.
- Original coordinates are translated to the top-left SVG origin; spacing and
  hole diameters are preserved. The HP outline extends 3.01998 mm to the left
  of the original layout's origin.
- The drill file places the final lower LED at original X = 42.4 mm; the layout
  table says 42.2 mm. This proposal follows the drill file.
- Eight 12.6 mm knobs, jack nuts, switch and amber LEDs are illustrative.
  Actual component dimensions and LED choice must be checked against the build.

## Files and regeneration

- `gargler-artwork.svg`: flat vector artwork, with real-size hole cutouts.
- `gargler-fitted.svg`: the same artwork with illustrative hardware.
- `gargler-modularcore.html`: standalone browser comparison.
- `hole-map.json`: mechanical coordinates in millimetres, top-left origin.
- `generate-panel.py` and `preview-template.html`: editable sources.
- `gargler-proposal.png`: browser screenshot of the complete design comparison.
- `gargler-artwork.png` and `gargler-fitted.png`: individual browser renders.

Python requires `fonttools` and the local DIN Condensed Bold font at the path
specified in the generator. `python generate-panel.py` regenerates the SVGs,
HTML and hole map. The PNGs are browser renders, preserving the SVG masks.
All delivered SVG lettering is outlined and needs no installed font.

This is a visual study, not a fabrication release. The four tones approximate
the branding study's proposed finishes. Copper, mask and silkscreen production
layers, spacing rules, clearances and an actual-size component fit check remain
to be prepared and validated. Existing Gerbers and circuit files are unchanged.

## Preview validation

Checked in Orca's real browser at 1500 × 1050 and 390 × 844. The narrow layout
stacks full-width panels without horizontal overflow. View selection, the
39-hole overlay, illustrative 16-LED motion and embedded SVG download links
were checked; the browser console reported no errors. Both SVGs contain
outlined lettering, and every artwork hole matches the source-derived drill
map to within the SVG's 0.0001 mm coordinate precision.
