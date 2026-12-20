"""Stage the ChordSeq Thonk project from its supplied panel and PCB references."""
import json
from pathlib import Path
import shutil
from mechanics import read_panel,verify
from chordseq_mechanics import corrected
from design import artwork,rear_artwork

FAMILY=Path(__file__).resolve().parents[1]
REPO=FAMILY.parents[1]/'EurorackChordSequencer'
root=FAMILY/'modules/chordseq';fab=root/'PanelFab';reference=fab/'reference'
reference.mkdir(parents=True,exist_ok=True)
for source,name in [
 ('GerberFiles_ThonkVersion/ChordSeq_Panel_Thonk.zip','original-panel-gerbers.zip'),
 ('GerberFiles_ThonkVersion/ChordSeq_CtrlBoard_Thonk.zip','control-board-thonk.zip'),
 ('PanelLayout_Thonk/Layout.md','original-layout.md'),
 ('PanelLayout_Orig/Layout.md','original-version-layout.md'),
 ('Schematic_BOM/BOM_Thonk.md','bom-thonk.md'),('README.md','original-readme.md')]:
    shutil.copyfile(REPO/source,reference/name)
m=read_panel(reference/'original-panel-gerbers.zip');m['holes'],edits=corrected(m)
bottom={12.3:'CLK',23.1:'STOP',33.9:'RST IN',44.7:'RESET',55.5:'DIR IN',66.3:'FLIP',77.1:'STEP',87.9:'CV 1',98.7:'RNG 1',109.5:'CV 2',120.3:'RNG 2',131.1:'CV 3',141.9:'RNG 3',152.7:'GATE'}
for h in m['holes']:
    x,y,k=h['x'],h['y'],h['kind']
    if k=='Pot':
        voice={23.5:1,48.5:2,73.5:3}[y];step=round((x-12.5)/20)+1
        h.update(label=f'CV {voice} / STEP {step}',step=step,voice=voice)
    elif k=='LED':
        if y<20:
            step=round((x-12.5)/20)+1;h.update(label=f'STEP {step}',step=step,lit=step==3)
        else:h.update(label='CLOCK LED' if x==5 else 'GATE LED',lit=True)
    elif k=='Mount':h['label']='Mount'
    elif y==112:h['label']=bottom[x]
    elif k=='Jack':h['label']=f'G{round((x-12.5)/20)+1}'
    elif x==82.5:h['label']='RND'
    else:h['label']=f'GATE {round((x-12.5)/20)+1}'
m.update(slug='chordseq',title='CHORDSEQ',repository='EurorackChordSequencer',hp=33,
         format_label='165 MM / THONK',tagline='MOTION IN HARMONY',variant='Thonk',release_name='chordseq-thonk-panel-revA')
m['notes']=[
 'Thonk control-board version. The original build uses different STOP/RND buttons and a different RND position.',
 'Original 165 x 128.5 mm outline and custom 159 mm horizontal mounting pitch retained. Allow 33 HP of rack space and use sliding nuts or check the rail; this is not a standard 33 HP panel width.',
 'RESET/FLIP inputs at x=33.9 / 55.5 mm use 6.101 mm jack holes; the buttons at x=44.7 / 66.3 mm use 5.101 mm holes. These four diameters correct the supplied panel to match the Thonk PCB and build photo.',
 'RND is centred at x=82.5, y=37.6 mm from the lower left, 0.1 mm above the table, matching the Thonk switch footprint.',
 'All 65 component centres and types are checked against the Thonk PCB; the largest remaining source rounding difference is 0.01 mm on RANGE 3. All 69 openings remain non-plated.'
]
(reference/'mechanics.json').write_text(json.dumps(m,indent=2)+'\n')
verify(fab,m)
for name in ['chordseq-front.jpg','chordseq-layout.jpg']:
    shutil.copyfile(FAMILY/'reference'/name,reference/name)
(reference/'hardware-sources.md').write_text('''# ChordSeq hardware references

- Front build photo: https://user-images.githubusercontent.com/97026614/150731201-aff2b512-5bf7-41cf-ba18-e26e32674c4d.JPG
- Layout drawing: https://user-images.githubusercontent.com/97026614/178217350-445b252a-9e8b-4062-8974-dd1c8840f9fd.jpg
- Dailywell 8M manufacturer drawing, mirrored by distributor: https://www.mantech.co.za/Datasheets/Products/8M-DAILYWELL-180601A.pdf
- BOM part: 8MS8P1B05VS2QES. The B05 drawing shows a 10-48 UNS threaded bushing; its larger 6.10 mm base flange stays behind the panel. The supplied 5.101 mm clearance-hole size is retained for the three pushbuttons. Verify actual shaft height, caps and panel standoff during physical fitting.
- Original sequencer and firmware credit: https://github.com/TimMJN/Arduino-Sequencer

The Thonk PCB rear view is mapped into panel front coordinates using X = 73.211 - pcb_X; Y from the lower edge = pcb_Y + 12.463 mm. Pot and switch slot centres, paired jack/LED pins and button pin groups independently identify all 65 components.
''')
source=fab/'source';source.mkdir(exist_ok=True)
for name in ['build.py','design.py','chordseq_art.py','chordseq_mechanics.py','geometry.py','svg_geometry.py','proofs.py','mechanics.py','requirements.txt','presentation.py','preview-template.html']:
    shutil.copyfile(FAMILY/'source'/name,source/name)
design=root/'PanelDesign';design.mkdir(exist_ok=True)
art=artwork(m)
(reference/'source-artwork.svg').write_text(art)
(reference/'rear-artwork.svg').write_text(rear_artwork(m))
(design/'chordseq-source-artwork.svg').write_text(art)
(design/'hole-map.json').write_text(json.dumps(m,indent=2)+'\n')
print('Staged ChordSeq Thonk: 69 holes; all 65 components verified against the control PCB.',flush=True)
