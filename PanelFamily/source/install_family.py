"""Install the reviewed new folders; refuse to overwrite differing files."""
import hashlib
import json
from pathlib import Path
import shutil
import argparse

FAMILY=Path(__file__).resolve().parents[1]
PARENT=FAMILY.parents[1]
MODULES=[('clonk','CLONK'),('wavefolder','EurorackWaveFolder'),('wavefreaker','EurorackWaveFreaker'),('rat','RAT'),('chordseq','EurorackChordSequencer')]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--only',choices=[m[0] for m in MODULES],nargs='+')
args=parser.parse_args()
if args.only:MODULES=[m for m in MODULES if m[0] in args.only]


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


plans=[];originals={}
prior=json.loads((FAMILY/'delivery.json').read_text()) if (FAMILY/'delivery.json').exists() else {'modules':[]}
receipt=[r for r in prior['modules'] if r['module'] not in {m[0] for m in MODULES}]
for slug,repo in MODULES:
    src=FAMILY/'modules'/slug;dst=PARENT/repo
    assert (dst/'.git').exists(),dst
    for folder in ['PanelFab','PanelDesign']:
        for p in (src/folder).rglob('*'):
            if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pyc' or p.name=='prepared-preview.png':continue
            target=dst/p.relative_to(src)
            if target.exists() and sha(target)!=sha(p):raise FileExistsError(f'Refusing to overwrite {target}')
            plans.append((p,target))
    for folder in dst.glob('GerberFiles*'):
        for p in folder.rglob('*'):
            if p.is_file():originals[p]=sha(p)
for source,target in plans:
    target.parent.mkdir(parents=True,exist_ok=True)
    if not target.exists():shutil.copy2(source,target)
    assert sha(source)==sha(target)
for p,digest in originals.items():assert sha(p)==digest
for slug,repo in MODULES:
    dst=PARENT/repo
    files=[target for _,target in plans if target.is_relative_to(dst)]
    receipt.append({'module':slug,'destination':str(dst),'files_verified':len(files),
                    'sha256':{str(p.relative_to(dst)):sha(p) for p in files}})
    print(f'{repo}: installed and hash-verified {len(files)} files',flush=True)
(FAMILY/'delivery.json').write_text(json.dumps({'modules':receipt,'original_gerber_files_unchanged':True},indent=2)+'\n')
