# MODUL.ARCORE / JLCPCB panel family

Six fabrication projects following the Gargler / Blanks de dingue style.
Open [modularcore-family.html](modularcore-family.html) for the self-contained preview. The final artwork comes from independently re-read Gerbers.
See the ordinary [PNG preview](modularcore-family.png) or print the [seven-page 1:1 proof](output/pdf/modularcore-family-1to1.pdf) at 100%. ChordSeq uses two A4 sheets to preserve its full 165 mm width.

## Upload these files to JLCPCB

Download the matching **UPLOAD** ZIP below and upload it intact, one design per order. For an existing order, use **Replace File**.
Each ZIP contains only seven Gerber layers and one drill file. The panel artwork and geometry are unchanged from the validated Rev J1 release.

**Do not upload an editable `-project.zip`, the repository ZIP, or a combined family bundle.** These contain sources and reference boards, not a single unambiguous production file set.

| Module | Format | JLCPCB upload | Fit proof |
| --- | ---: | --- | --- |
| GARGLER | 16 HP | [UPLOAD-GARGLER-RevJ1.zip](JLCPCB_UPLOAD/UPLOAD-GARGLER-RevJ1.zip) | [1:1 PDF](modules/gargler/PanelFab/release/output/pdf/gargler-panel-revJ1-1to1.pdf) |
| CLONK | 12 HP | [UPLOAD-CLONK-RevJ1.zip](JLCPCB_UPLOAD/UPLOAD-CLONK-RevJ1.zip) | [1:1 PDF](modules/clonk/PanelFab/release/output/pdf/clonk-panel-revJ1-1to1.pdf) |
| WAVEFOLDER | 5 HP | [UPLOAD-WAVEFOLDER-RevJ1.zip](JLCPCB_UPLOAD/UPLOAD-WAVEFOLDER-RevJ1.zip) | [1:1 PDF](modules/wavefolder/PanelFab/release/output/pdf/wavefolder-panel-revJ1-1to1.pdf) |
| WAVEFREAKER | 12 HP | [UPLOAD-WAVEFREAKER-RevJ1.zip](JLCPCB_UPLOAD/UPLOAD-WAVEFREAKER-RevJ1.zip) | [1:1 PDF](modules/wavefreaker/PanelFab/release/output/pdf/wavefreaker-panel-revJ1-1to1.pdf) |
| RAT | 8 HP | [UPLOAD-RAT-RevJ1.zip](JLCPCB_UPLOAD/UPLOAD-RAT-RevJ1.zip) | [1:1 PDF](modules/rat/PanelFab/release/output/pdf/rat-panel-revJ1-1to1.pdf) |
| CHORDSEQ / Thonk | 165 MM / THONK | [UPLOAD-CHORDSEQ-THONK-RevJ1.zip](JLCPCB_UPLOAD/UPLOAD-CHORDSEQ-THONK-RevJ1.zip) | [1:1 PDF](modules/chordseq/PanelFab/release/output/pdf/chordseq-thonk-panel-revJ1-1to1.pdf) |

All six releases passed KiCad DRC and independent Gerber/Excellon readback checks: 172 holes total. Physical fit and supplier CAM approval remain to be checked using the supplied 1:1 templates.

Mechanical decisions:

- Gargler: original 16 HP outline and all 39 holes retained. TOIL / NLC credits in white on both faces.
- CLONK: all 21 source holes retained; gate jack left, LED right, correcting swapped labels in the old layout table.
- WaveFolder: original 25 mm panel and custom 19 mm mounting pitch retained; use sliding nuts or check the actual rail.
- WaveFreaker: new 12 HP frame, source component layout centred +4.36 mm in X, four new mounts. Print and fit to the actual build.
- RAT: two MIX pot holes corrected +0.459 mm in X to agree with both control-PCB versions. Other holes and outline retained.
- ChordSeq: Thonk version, original 165 mm width and custom 159 mm mount pitch. RESET/FLIP jack/button diameters and the RND centre are corrected to match the Thonk PCB. All 65 control centres/types are independently cross-checked; 69 total holes.

Manufacture at JLCPCB as FR4 / black solder mask / ENIG gold hatch / white ink, 2 layers, nominal 1.6 mm, 1 oz copper. See each project's README for the full order specification and checks.

<details>
<summary>Editable sources and batch download — do not upload these archives directly</summary>

[Complete editable bundle](modularcore-panels-revJ1-projects.zip) contains all six source projects and this preview. It is not a factory upload.

| Module | Editable sources only |
| --- | --- |
| GARGLER | [Project ZIP](modules/gargler/PanelFab/gargler-panel-revJ1-project.zip) |
| CLONK | [Project ZIP](modules/clonk/PanelFab/clonk-panel-revJ1-project.zip) |
| WAVEFOLDER | [Project ZIP](modules/wavefolder/PanelFab/wavefolder-panel-revJ1-project.zip) |
| WAVEFREAKER | [Project ZIP](modules/wavefreaker/PanelFab/wavefreaker-panel-revJ1-project.zip) |
| RAT | [Project ZIP](modules/rat/PanelFab/rat-panel-revJ1-project.zip) |
| CHORDSEQ / Thonk | [Project ZIP](modules/chordseq/PanelFab/chordseq-thonk-panel-revJ1-project.zip) |

[Batch download of the six upload ZIPs](modularcore-jlcpcb-revJ1-gerbers.zip): extract this outer bundle first, then upload one `UPLOAD-…-RevJ1.zip` per order.

</details>

`source/prepare_jlcpcb.py` refreshes all six staged builders and their outlined signatures. The original source drawings and mechanical references are preserved. `source/package_family.py` packages validated releases and byte-identical upload copies. Each module's own `PanelFab/source/build.py` can rebuild independently from its preserved references.
