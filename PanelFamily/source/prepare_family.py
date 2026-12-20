"""Stage four independent panel projects without modifying their repositories."""
import json
from pathlib import Path
import shutil
from mechanics import read_panel,verify
from design import artwork,rear_artwork

FAMILY=Path(__file__).resolve().parents[1]
PARENT=FAMILY.parents[1]
MODULES=[
 ('clonk','CLONK','CLONK','Clonk_Panel.zip',12,'METAL HAS MEMORY'),
 ('wavefolder','EurorackWaveFolder','WAVEFOLDER','Gerber_WaveFolderPanel.zip',5,'BEND THE RULES'),
 ('wavefreaker','EurorackWaveFreaker','WAVEFREAKER',None,12,'NORMAL IS OVER'),
 ('rat','RAT','RAT','RAT_Panel.zip',8,'BITE TWICE')]

CONTROL={
 'clonk':[(27.5,110,'MOD FREQ'),(10,103,'ATTACK'),(45,103,'OSC FREQ'),(27.5,85,'CUTOFF'),(10,78,'DECAY'),(45,78,'RES'),(10,56,'FAST / SLOW'),(27.5,56,'SINE / SQR'),(45,56,'GATE / TRIG'),(45,43,'GATE'),(10,43,'GATE'),(27.5,36,'MOD LEVEL'),(10,29,'EXT MOD'),(45,29,'EXT IN'),(10,15,'AD OUT'),(27.5,15,'MOD OUT'),(45,15,'OUT')],
 'wavefolder':[(12.5,105,'SHAPE'),(12.5,80,'RANGE'),(12.5,55,'RANGE CV'),(12.5,32.5,'RANGE CV'),(7.5,15,'IN'),(17.5,15,'OUT')],
 'rat':[(11,105,'DIST 1'),(29,105,'DIST 2'),(11,80,'FILTER 1'),(29,80,'FILTER 2'),(11,55,'MIX 1'),(29,55,'MIX 2'),(11,30,'IN 1'),(29,30,'IN 2'),(11,15,'OUT 1'),(29,15,'OUT 2')],
 'wavefreaker':[(11,110,'IN LVL','Pot'),(29,110,'SHAPE','Pot'),(44,110,'SIGNAL','LED'),(11,85,'PLS LVL','Pot'),(29,85,'SHAPER MODE','Toggle'),(11,60,'SUB 1 LVL','Pot'),(29,60,'WAVE LVL','Pot'),(44,57,'SHAPE CV 1','Jack'),(44,45,'SHAPE CV 2','Jack'),(11,35,'SUB 2 LVL','Pot'),(29,35,'STEP LVL','Pot'),(44,27,'STEP CV 1','Jack'),(11,15,'IN','Jack'),(29,15,'OUT','Jack'),(44,15,'STEP CV 2','Jack')]
}

for slug,repo,title,archive,hp,tagline in MODULES:
    root=FAMILY/'modules'/slug
    fab=root/'PanelFab';reference=fab/'reference';reference.mkdir(parents=True,exist_ok=True)
    src=PARENT/repo
    shutil.copyfile(src/'PanelLayout/Layout.md',reference/'original-layout.md')
    shutil.copyfile(src/'README.md',reference/'original-readme.md')
    if archive:
        shutil.copyfile(src/'GerberFiles'/archive,reference/'original-panel-gerbers.zip')
        m=read_panel(reference/'original-panel-gerbers.zip')
        if slug=='rat':
            for h in m['holes']:
                if h['kind']=='Pot' and abs(h['y']-(m['height_mm']-55))<.001:h['x']=round(h['x']+.459,3)
        for h in m['holes']:
            if h['kind']=='Mount':h['label']='Mount';continue
            labels=[s[2] for s in CONTROL[slug] if abs(s[0]-m['source_x_min_mm']-h['x'])<.001 and abs(m['height_mm']-s[1]-h['y'])<.001]
            assert len(labels)==1,(slug,h,labels)
            h['label']=labels[0]
    else:
        m=dict(width_mm=60.72,height_mm=128.5,source_x_min_mm=-4.36,origin='top-left',holes=[])
        for x,y,label,kind in CONTROL[slug]:
            m['holes'].append(dict(x=x+4.36,y=128.5-y,diameter={'Pot':8.,'Jack':6.101,'Toggle':6.501,'LED':3.101}[kind],kind=kind,label=label))
        for x,y in [(7.5,3),(53.22,3),(7.5,125.5),(53.22,125.5)]:
            m['holes'].append(dict(x=x,y=y,diameter=3.2,kind='Mount',label='Mount'))
    m.update(slug=slug,title=title,hp=hp,tagline=tagline,repository=repo)
    m['notes']={
      'clonk':['Gate jack is on the left; LED is on the right, following the original panel and control PCB. The layout table swaps them.','All 21 source holes and the source outline are retained.'],
      'wavefolder':['Source panel is 25 mm wide (5 HP envelope). The original four mounting holes at x=3 and 22 mm are retained. Their 19 mm pitch is custom: use sliding nuts or verify the actual rail.','All 10 source holes and the source outline are retained.'],
      'wavefreaker':['New 60.72 x 128.5 mm / 12 HP frame. Source 52 mm component layout is centred with a +4.36 mm X translation.','All 15 relative component centres are retained. Four new 3.2 mm mounts at x=7.50 / 53.22 and y=3 / 125.5 mm.','New shaft openings: pots 8 mm, jacks 6.101 mm, toggle 6.501 mm, LED 3.101 mm. Confirm shaft diameters and body fit on the actual build.'],
      'rat':['The two MIX pot openings are corrected +0.459 mm in X to 11 and 29 mm, matching both control-PCB versions and the layout table.','The source outline, other 12 holes and all hole diameters are retained.']
    }[slug]
    if slug=='rat':
        for variant in ['Orig','Thonk']:
            shutil.copyfile(src/f'GerberFiles/RAT_CtrlBoard_{variant}.zip',reference/f'control-board-{"original" if variant=="Orig" else "thonk"}.zip')
    elif slug=='wavefreaker':shutil.copyfile(src/'GerberFiles/Gerber_CtrlBoard_Thonk.zip',reference/'control-board-thonk.zip')
    elif slug=='clonk':shutil.copyfile(src/'GerberFiles/Clonk_CtrlBoard_Thonk.zip',reference/'control-board-thonk.zip')
    (reference/'mechanics.json').write_text(json.dumps(m,indent=2)+'\n')
    verify(fab,m)
    source=fab/'source';source.mkdir(exist_ok=True)
    for name in ['build.py','design.py','geometry.py','svg_geometry.py','proofs.py','mechanics.py','requirements.txt','presentation.py','preview-template.html']:
        p=FAMILY/'source'/name
        if p.exists():shutil.copyfile(p,source/name)
    design=root/'PanelDesign';design.mkdir(exist_ok=True)
    svg=artwork(m)
    (reference/'source-artwork.svg').write_text(svg)
    (reference/'approved-artwork.svg').unlink(missing_ok=True)
    (reference/'rear-artwork.svg').write_text(rear_artwork(m))
    (design/f'{slug}-source-artwork.svg').write_text(svg)
    (design/'hole-map.json').write_text(json.dumps(m,indent=2)+'\n')
    print(f'{title}: staged {len(m["holes"])} holes / {m["width_mm"]:.5f} mm',flush=True)
