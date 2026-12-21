"""Install validated staged panels into the sibling module repositories.

Only unchanged tracked files, identical installed files, or new paths can be
replaced. User edits and unknown files block the entire operation at preflight.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

FAMILY=Path(__file__).resolve().parents[1]
PARENT=FAMILY.parent.parent
MODULES=[('gargler','GARGLER'),('clonk','CLONK'),('wavefolder','EurorackWaveFolder'),('wavefreaker','EurorackWaveFreaker'),('rat','RAT'),('chordseq','EurorackChordSequencer')]


def deliverable(p):
    return p.is_file() and '__pycache__' not in p.parts and 'tmp' not in p.parts and p.suffix!='.pyc' and p.name not in ['.DS_Store','prepared-preview.png']


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only',nargs='+',choices=[s for s,_ in MODULES])
    args=parser.parse_args();jobs=[]
    for slug,repo in MODULES:
        if args.only and slug not in args.only:continue
        src=FAMILY/'modules'/slug;dst=PARENT/repo
        checks=json.loads((src/'PanelFab/release/checks.json').read_text())
        assert checks['revision']=='J1' and checks['drc_violations']==0
        expected={str(p.relative_to(src)):p for folder in ['PanelFab','PanelDesign','JLCPCB_UPLOAD'] for p in (src/folder).rglob('*') if deliverable(p)}
        tracked=set(subprocess.check_output(['git','ls-files','-z','--','PanelFab','PanelDesign','JLCPCB_UPLOAD'],cwd=dst).decode().split('\0'))-{''}
        for rel in set(expected)|tracked:
            target=dst/rel
            if not target.exists():
                assert rel not in tracked,f'Local deletion would change: {target}'
                continue
            if rel in expected and target.read_bytes()==expected[rel].read_bytes():continue
            assert rel in tracked,f'Untracked local file would change: {target}'
            previous=subprocess.check_output(['git','show','HEAD:'+rel],cwd=dst)
            assert target.read_bytes()==previous,f'Local edit would change: {target}'
        jobs.append((slug,src,dst,expected,tracked))
    receipt=[]
    for slug,src,dst,expected,tracked in jobs:
        for rel in tracked-set(expected):(dst/rel).unlink(missing_ok=True)
        for rel,source in expected.items():
            target=dst/rel;target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(source,target)
            assert target.read_bytes()==source.read_bytes()
        receipt.append({'module':slug,'destination':str(dst),'files_verified':len(expected),'revision':'J1'})
        print(f'{slug}: installed and byte-verified {len(expected)} files',flush=True)
    (FAMILY/'delivery.json').write_text(json.dumps({'modules':receipt,'original_circuit_gerbers_unchanged':True},indent=2)+'\n')

if __name__=='__main__':main()
