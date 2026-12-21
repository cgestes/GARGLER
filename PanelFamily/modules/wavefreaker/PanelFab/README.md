# WAVEFREAKER / MODUL.ARCORE panel / Rev J1

Fabrication artwork in the Gargler / Blanks de dingue visual language.
JLCPCB Gold hatch: black solder mask, exposed ENIG gold and white legends.
The front signature follows the three-dot/trace MODUL.ARCORE mark from Blanks de dingue.
Circuit credits **TOIL / MFOS** are visible in white ink on both faces.
The rear carries white identification only, with no copper artwork.

## Upload to JLCPCB

**[Download UPLOAD-WAVEFREAKER-RevJ1.zip](../JLCPCB_UPLOAD/UPLOAD-WAVEFREAKER-RevJ1.zip)** and upload it intact, one design per order. Use **Replace File** on an existing order.

This contains exactly seven Gerber layers and one metric Excellon file, with all holes non-plated. It is identical to [the validated Gerber ZIP](release/wavefreaker-panel-revJ1-gerbers.zip).

**Do not upload `-project.zip`, the repository ZIP or a combined family bundle.** Editable packages contain source files and reference boards; they are not factory uploads. JLCPCB needs the [Gerber and drill files](https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-9) for this panel only.

## Preview, verification and editing

- **Editable project:** [KiCad project](release/kicad/wavefreaker-panel-revJ1.kicad_pro), with the `.kicad_pcb` alongside it.
- **Actual-size fit template:** [A4 PDF](release/output/pdf/wavefreaker-panel-revJ1-1to1.pdf), front art and drill geometry at 1:1.
- **Exported-layer render:** [wavefreaker-gerber-proof.png](release/wavefreaker-gerber-proof.png).
- **Validation:** [checks.json](release/checks.json), [KiCad DRC](release/drc.json), [drill report](release/drill-report.txt), [checksums](release/SHA256SUMS.txt).
- **Source archive — do not upload to JLCPCB:** [wavefreaker-panel-revJ1-project.zip](wavefreaker-panel-revJ1-project.zip), including fabrication files, sources, reference boards and browser artwork.
- **Interactive preview:** [PanelDesign](../PanelDesign/wavefreaker-modularcore.html). Self-contained HTML with fitted/artwork modes and hole overlay. The artwork comes from the re-read Gerbers; hardware is illustrative.

## Mechanical definition

Panel: **60.72000 × 128.50000 mm**, 12 HP envelope; 19 holes.
Mount centres: X = 7.50000 / 53.22000 mm; Y = 3.00000 / 125.50000 mm in the panel lower-left coordinate convention.
`reference/mechanics.json` and `release/hole-map.json` use the upper-left origin, X right and Y down. Source archives and layout tables are preserved in `reference/`.

- New 60.72 x 128.5 mm / 12 HP frame. Source 52 mm component layout is centred with a +4.36 mm X translation.
- All 15 relative component centres are retained. Four new 3.2 mm mounts at x=7.50 / 53.22 and y=3 / 125.5 mm.
- New shaft openings: pots 8 mm, jacks 6.101 mm, toggle 6.501 mm, LED 3.101 mm. Confirm shaft diameters and body fit on the actual build.

| Feature | Diameter (mm) | Count |
| --- | ---: | ---: |
| Jack | 6.101 | 6 |
| LED | 3.101 | 1 |
| Mount | 3.200 | 4 |
| Pot | 8.000 | 7 |
| Toggle | 6.501 | 1 |

Print the PDF on A4 at **100% / Actual size**, with Fit to page disabled. Measure the 100 mm rule, then check the template against the control board, actual components and rails. Confirm thread and shaft lengths for a 1.6 mm panel. Physical fit and fabrication have not yet been tested.

## Fabrication specification

Target: **JLCPCB / Gold hatch / Rev J1**, matching the JLCPCB Blanks de dingue edition.
Upload the Gerber ZIP as **Single PCB**, one design, bare board without assembly.

| Setting | Required value |
| --- | --- |
| Construction | 2-layer PCB / nominal 1.6 mm / 1 oz copper |
| Core | FR4 |
| Mask | Black on both sides |
| Exposed metal | ENIG gold |
| Legend | White on both faces |
| Holes | All non-plated |
| Stencil / assembly | None |

Thin copper strokes are exposed as gold; broad fills use diagonal gold openings, nominally 0.22 mm wide on a 0.64 mm normal pitch. The remaining copper is covered by black mask. The preview uses dark covered copper, gold and white; there is no visible orange copper finish.

Select **no added marks** and **production file confirmation**. The material and finish settings must be selected when ordering; Gerbers alone do not set these options. See [JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities), [marking options](https://jlcpcb.com/help/article/how-to-mark-on-pcb) and [production file confirmation](https://jlcpcb.com/help/article/how-to-confirm-the-production-file).

Suggested order note: "Decorative Eurorack faceplate. Isolated copper, gold hatch openings and white artwork are intentional. Preserve the artwork, readable front/rear credits and all non-plated holes. Contact me before changing artwork or adding marks."

Review the downloaded production files for clipped lettering, removed islands, filled mask openings and the correct NPTH geometry before approving manufacture. Colours are simulated; no physical finish sample has been inspected.

JLCPCB routes holes of 6.3 mm or larger; allow for routing tolerances. This includes the 8 mm pot openings and any 6.501 mm toggle openings. Confirm fit with the actual hardware. Do not mirror any manufacturing file.

## Artwork and verification

The source drawing is `reference/source-artwork.svg`; `reference/identity.svg` replaces the footer and supplies the rear signature and credits. Both are outlined. `reference/identity.json` records the expected lettering. Minimum-feature cleanup is applied before export. `PanelDesign/wavefreaker-artwork.svg` and the fitted preview show the final manufacturing geometry, not an earlier sketch.

The builder requires zero KiCad DRC violations. It then extracts the upload ZIP and re-reads every Gerber and the Excellon file with Gerbonara. It verifies:

- the outline, all 19 hole positions and diameters, and non-plated metadata;
- independent source-to-panel geometry, including the explicitly documented corrections/new frame;
- each exported artwork layer against its prepared geometry;
- widths and gaps: copper 0.153 mm, mask 0.150 mm, ink 0.150 mm;
- artwork-to-hole and artwork-to-edge space ≥0.50 mm;
- ink-to-mask space ≥0.15 mm, with no rear copper or decorative mask openings;
- every MODUL.ARCORE and upstream-credit character, open letter counter and inter-character gap on both plotted faces;
- copper underneath every decorative mask opening;
- true-size PDF geometry and disabled automatic print scaling.

Feature checks use KLayout on a 1 µm grid. Width/notch checks use a 45° angle filter to exclude tangents along one rounded tip; island gaps use no angle filter. Geometry checks are not a physical fit test or supplier CAM approval.

## Rebuild

Requires Python 3.12, KiCad CLI (validated with 10.0.5) and the Cairo shared library. From `PanelFab`:

```sh
uv run --python 3.12 --no-project --with-requirements source/requirements.txt python source/build.py --output /tmp/wavefreaker-rebuild
```

The builder finds `kicad-cli` on PATH, with a fallback to the macOS KiCad application; override with `--kicad-cli` if required. Omit `--output` to replace the generated `release` after all checks pass. It also regenerates sibling `PanelDesign` previews; preserve manual edits first. Source circuit boards and Gerbers are never modified.

`source/design.py` generates the original outlined SVGs; `source/identity.py` regenerates the signature and credits. Both use macOS DIN Condensed Bold. The font is **not** required to rebuild the supplied fabrication artwork, PDFs or previews. The board and SVGs contain outlined lettering. `geometry.py` and the SVG parser are adapted from the sibling Blanks de dingue/Gargler pipeline.

The project archive is a delivery snapshot; run the builder and repackage deliberately after edits. KiCad export timestamps can change archive hashes without changing physical geometry. Circuit provenance remains TOIL; original documentation is preserved in `reference/`.
