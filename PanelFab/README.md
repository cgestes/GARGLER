# GARGLER panel / Rev A

Fabrication files for the approved MODUL.ARCORE Gargler panel. The module's
original 16 HP outline and all 39 hole positions and diameters are retained.
The front uses copper, exposed gold and white ink on a black substrate. The
rear has white identification lettering and no copper artwork.

## Files to use

- **Complete editable package:**
  [gargler-panel-revA-project.zip](gargler-panel-revA-project.zip), containing
  the board, source scripts, reference art, fabrication ZIP, proofs and checks.
- **Upload to the board fabricator:**
  [gargler-panel-revA-gerbers.zip](release/gargler-panel-revA-gerbers.zip).
  This archive contains one panel only, with seven Gerber layers and one
  metric Excellon file. Every hole is non-plated.
- **Editable board:**
  [gargler-panel-revA.kicad_pro](release/kicad/gargler-panel-revA.kicad_pro).
  Open the project in KiCad; the `.kicad_pcb` alongside it holds all geometry.
- **Actual-size front and hole template:**
  [gargler-panel-revA-1to1.pdf](release/output/pdf/gargler-panel-revA-1to1.pdf).
- **Render of the exported layers:**
  [gargler-gerber-proof.png](release/gargler-gerber-proof.png).
- **Validation receipt:** [checks.json](release/checks.json), plus the KiCad
  [DRC report](release/drc.json) and [drill report](release/drill-report.txt).

## Fabrication specification

The target is [OSH Park After Dark](https://docs.oshpark.com/services/afterdark/),
matching the Blanks de dingue panels. Request the same construction at another
supplier only if they can provide it.

| Setting | Required value |
| --- | --- |
| Construction | 2-layer PCB, nominal 1.6 mm |
| Core | Black, opaque FR-4 |
| Copper | 1 oz |
| Solder mask | Clear, both faces |
| Exposed-metal finish | ENIG gold |
| Legend | White |
| Holes | All non-plated |
| Stencil / assembly | None |

Clear mask over copper produces the copper tone; openings in the mask expose
the gold finish. Opaque black solder mask would hide the copper artwork.
The colour choices are not encoded by the Gerber ZIP itself: select the
specified service/materials when ordering. Ask for fabrication markings to
stay off the front artwork.

The fabricator lists larger milling tolerances for holes above 6.35 mm.
That applies to the eight 8.000 mm pot holes and the 6.501 mm toggle hole.
Their original sizes have been retained.

## Mechanical check

Print the PDF on A4 at **100% / Actual size**, with Fit to page disabled.
Measure the 100 mm rule first. Check the template against the control board,
rails, actual hardware and the shaft/thread lengths for a 1.6 mm panel.

| Feature | Diameter (mm) | Count |
| --- | ---: | ---: |
| LED | 3.101 | 16 |
| Mounting screw | 3.200 | 4 |
| Push button | 5.101 | 2 |
| Jack | 6.101 | 8 |
| Toggle | 6.501 | 1 |
| Potentiometer | 8.000 | 8 |

Panel size: **81.03981 x 128.49974 mm**. The centre-to-centre mounting pitch is
66.04 mm horizontally and 122.50 mm vertically. Source mechanical geometry is
preserved in `reference/original-panel-gerbers.zip`. This uses the original
circular screw holes. One lower LED follows original drill X = 42.4 mm, rather
than the 42.2 mm typo in the repository's layout table.

## Production artwork

The approved vector drawing is preserved in `reference/approved-artwork.svg`.
Production adjustments retain the layout, labels and four-material palette:

- The 16 LED collars are slightly wider in diameter for copper-to-hole space.
- The central field uses 23 evenly spaced contour lines in place of 27 lines
  that pinched together. This keeps individual lines visible after etching.
- The four small wave bundles use regular spacing and printable line widths.
- The small TOIL credit is enlarged for legibility.
- Masks are resolved into geometry; all lettering is polygons, with no font
  dependency in the board or fabrication files.

The rear lettering is mirrored once into KiCad's top-view coordinates and
reads normally when viewed from behind. Do not mirror the Gerbers or drill file.
Gold comes from the intersection of copper and mask openings. White ink has
clearance from the exposed-gold windows. Finish colours in the proof are
simulations; actual registration and appearance remain subject to manufacture.

## Checks and rebuilding

The build requires a clean KiCad DRC, then reopens the fabrication ZIP and reads
its Gerbers and Excellon independently with Gerbonara. It verifies:

- the rectangular outline and all 39 drill positions and diameters;
- agreement between each exported layer and its prepared geometry;
- copper width/gap at 0.153 mm, mask at 0.102 mm, and ink at 0.127 mm;
- copper clearance from holes at 0.381 mm and artwork from the perimeter;
- at least 0.10 mm separation between ink and mask windows;
- no rear copper artwork;
- actual-size geometry and disabled automatic scaling in the PDF.

Feature checks use KLayout polygon geometry on a 1 micrometre grid. Width and
notch checks exclude tangents along the same rounded tip using a 45-degree
filter; gaps between separate islands are checked without that angle filter.
These are manufacturing geometry checks, not a physical fit test or supplier
CAM approval. Checksums in `release/SHA256SUMS.txt` identify the delivered files.

With Python 3.12, KiCad CLI and the Cairo shared library installed:

```sh
uv run --python 3.12 --no-project --with-requirements source/requirements.txt python source/build.py --output /tmp/gargler-rebuild
```

Run from `PanelFab`. The builder locates `kicad-cli` on PATH, falling back to its
macOS application path. Override with `--kicad-cli` if needed. Omit `--output`
to regenerate `release` after all checks pass; preserve any manual board edits
first. Original artwork and source module Gerbers are never overwritten.

`source/geometry.py` comes from the sibling Blanks de dingue fabrication
pipeline; the panel's line spacing is drawn to accommodate its cleanup margin.
The SVG reader supports the primitives and masks in the supplied drawing and
rejects unsupported constructs. KiCad export timestamps may make new archive
hashes differ even when the physical geometry is unchanged.
