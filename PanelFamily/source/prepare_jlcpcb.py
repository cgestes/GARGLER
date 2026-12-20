"""Refresh common builders and outlined identity artwork for all six staged panels."""
from pathlib import Path
import shutil,json
from identity import generate
from mechanics import verify
FAMILY=Path(__file__).resolve().parents[1]
SLUGS=['gargler','clonk','wavefolder','wavefreaker','rat','chordseq']
COMMON=['build.py','design.py','geometry.py','svg_geometry.py','proofs.py','mechanics.py','requirements.txt','presentation.py','preview-template.html','identity.py']
for slug in SLUGS:
    fab=FAMILY/'modules'/slug/'PanelFab'
    m=json.loads((fab/'reference/mechanics.json').read_text())
    verify(fab,m);generate(fab,m)
    source=fab/'source';source.mkdir(exist_ok=True)
    for name in COMMON+(['chordseq_art.py','chordseq_mechanics.py'] if slug=='chordseq' else []):
        shutil.copyfile(FAMILY/'source'/name,source/name)
    design=fab.parent/'PanelDesign';design.mkdir(exist_ok=True)
    shutil.copyfile(fab/'reference/source-artwork.svg',design/(slug+'-source-artwork.svg'))
    print(slug+': prepared JLCPCB builder and outlined signature',flush=True)
