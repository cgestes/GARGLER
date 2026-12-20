# MODUL.ARCORE / JLCPCB panel family

Six fabrication projects following the Gargler / Blanks de dingue style.
Open [modularcore-family.html](modularcore-family.html) for the self-contained preview. The final artwork comes from independently re-read Gerbers.
See the ordinary [PNG preview](modularcore-family.png) or print the [seven-page 1:1 proof](output/pdf/modularcore-family-1to1.pdf) at 100%. ChordSeq uses two A4 sheets to preserve its full 165 mm width.

| Module | Format | Gerbers | Project | Fit proof |
| --- | ---: | --- | --- | --- |
| GARGLER | 16 HP | [ZIP](modules/gargler/PanelFab/release/gargler-panel-revJ1-gerbers.zip) | [editable package](modules/gargler/PanelFab/gargler-panel-revJ1-project.zip) | [1:1 PDF](modules/gargler/PanelFab/release/output/pdf/gargler-panel-revJ1-1to1.pdf) |
| CLONK | 12 HP | [ZIP](modules/clonk/PanelFab/release/clonk-panel-revJ1-gerbers.zip) | [editable package](modules/clonk/PanelFab/clonk-panel-revJ1-project.zip) | [1:1 PDF](modules/clonk/PanelFab/release/output/pdf/clonk-panel-revJ1-1to1.pdf) |
| WAVEFOLDER | 5 HP | [ZIP](modules/wavefolder/PanelFab/release/wavefolder-panel-revJ1-gerbers.zip) | [editable package](modules/wavefolder/PanelFab/wavefolder-panel-revJ1-project.zip) | [1:1 PDF](modules/wavefolder/PanelFab/release/output/pdf/wavefolder-panel-revJ1-1to1.pdf) |
| WAVEFREAKER | 12 HP | [ZIP](modules/wavefreaker/PanelFab/release/wavefreaker-panel-revJ1-gerbers.zip) | [editable package](modules/wavefreaker/PanelFab/wavefreaker-panel-revJ1-project.zip) | [1:1 PDF](modules/wavefreaker/PanelFab/release/output/pdf/wavefreaker-panel-revJ1-1to1.pdf) |
| RAT | 8 HP | [ZIP](modules/rat/PanelFab/release/rat-panel-revJ1-gerbers.zip) | [editable package](modules/rat/PanelFab/rat-panel-revJ1-project.zip) | [1:1 PDF](modules/rat/PanelFab/release/output/pdf/rat-panel-revJ1-1to1.pdf) |
| CHORDSEQ / Thonk | 165 MM / THONK | [ZIP](modules/chordseq/PanelFab/release/chordseq-thonk-panel-revJ1-gerbers.zip) | [editable package](modules/chordseq/PanelFab/chordseq-thonk-panel-revJ1-project.zip) | [1:1 PDF](modules/chordseq/PanelFab/release/output/pdf/chordseq-thonk-panel-revJ1-1to1.pdf) |

All six releases passed KiCad DRC and independent Gerber/Excellon readback checks: 172 holes total. Physical fit and supplier CAM approval remain to be checked using the supplied 1:1 templates.

Mechanical decisions:

- Gargler: original 16 HP outline and all 39 holes retained. TOIL / NLC credits in white on both faces.
- CLONK: all 21 source holes retained; gate jack left, LED right, correcting swapped labels in the old layout table.
- WaveFolder: original 25 mm panel and custom 19 mm mounting pitch retained; use sliding nuts or check the actual rail.
- WaveFreaker: new 12 HP frame, source component layout centred +4.36 mm in X, four new mounts. Print and fit to the actual build.
- RAT: two MIX pot holes corrected +0.459 mm in X to agree with both control-PCB versions. Other holes and outline retained.
- ChordSeq: Thonk version, original 165 mm width and custom 159 mm mount pitch. RESET/FLIP jack/button diameters and the RND centre are corrected to match the Thonk PCB. All 65 control centres/types are independently cross-checked; 69 total holes.

Manufacture at JLCPCB as FR4 / black solder mask / ENIG gold hatch / white ink, 2 layers, nominal 1.6 mm, 1 oz copper. See each project's README for the full order specification and checks. No fabrication order has been placed.

[Complete editable bundle](modularcore-panels-revJ1-projects.zip) contains all six editable project snapshots and this preview. [Download all six Gerber ZIPs](modularcore-jlcpcb-revJ1-gerbers.zip), extract the bundle, then upload one module ZIP per order. Each module has its own upload ZIP; do not upload the complete project bundle as one PCB.

`source/prepare_jlcpcb.py` refreshes all six staged builders and their outlined signatures. The original source drawings and mechanical references are preserved. `source/package_family.py` packages validated releases. Each module's own `PanelFab/source/build.py` can rebuild independently from its preserved references.
