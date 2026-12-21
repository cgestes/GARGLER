"""Write delivery notes and project archives after validation."""
from collections import Counter
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from presentation import family_page
from pypdf import PdfReader,PdfWriter
from pypdf.generic import DictionaryObject,NameObject

FAMILY=Path(__file__).resolve().parents[1]
SLUGS=['gargler','clonk','wavefolder','wavefreaker','rat','chordseq']


def archive(path,files,base):
    with ZipFile(path,'w',ZIP_DEFLATED,compresslevel=9) as z:
        for f in sorted(files):z.write(f,f.relative_to(base))
    with ZipFile(path) as z:assert z.testzip() is None


def deliverable(p):
    return p.is_file() and 'tmp' not in p.parts and p.name!='.DS_Store' and '__pycache__' not in p.parts and p.suffix!='.pyc' and p.name!='prepared-preview.png' and not p.name.endswith('-project.zip')


rows=[]
for slug in SLUGS:
    root=FAMILY/'modules'/slug;fab=root/'PanelFab'
    m=json.loads((fab/'reference/mechanics.json').read_text())
    checks=json.loads((fab/'release/checks.json').read_text())
    assert checks['drc_violations']==0
    name=m.get('release_name',slug+'-panel-revJ1')
    counts=Counter((h['kind'],h['diameter']) for h in m['holes'])
    table='\n'.join(f'| {kind} | {d:.3f} | {count} |' for (kind,d),count in sorted(counts.items()))
    notes='\n'.join('- '+s for s in m['notes'])
    mounts=sorted(set(h['x'] for h in m['holes'] if h['kind']=='Mount'))
    title=m['title']+(' / '+m['variant'] if m.get('variant') else '')
    upload_name='UPLOAD-'+('CHORDSEQ-THONK' if slug=='chordseq' else slug.upper())+'-RevJ1.zip'
    gerbers=fab/'release'/(name+'-gerbers.zip')
    payload=gerbers.read_bytes()
    assert hashlib.sha256(payload).hexdigest()==checks['sha256']['gerber_zip']
    with ZipFile(gerbers) as z:
        assert z.testzip() is None
        assert len(z.namelist())==8 and all(Path(n).name==n for n in z.namelist())
        assert {Path(n).suffix for n in z.namelist()}=={'.gtl','.gbl','.gts','.gbs','.gto','.gbo','.gm1','.drl'}
    upload_folder=root/'JLCPCB_UPLOAD';upload_folder.mkdir(exist_ok=True)
    (upload_folder/upload_name).write_bytes(payload)
    (upload_folder/'README.md').write_text(f'''# {title}: JLCPCB upload

**[Download {upload_name}]({upload_name})**

Upload this ZIP intact as one design. For an existing order, use **Replace File** with this ZIP.
It contains only seven Gerber layers and one metric Excellon drill file, with all holes non-plated.
It is a byte-for-byte copy of the validated Rev J1 Gerber ZIP in `PanelFab/release`.

Choose 2-layer FR4, 1.6 mm, 1 oz copper, black solder mask, white silkscreen and ENIG gold. No stencil or assembly.
See [PanelFab](../PanelFab/README.md) for the full specification and fit checks.

**Do not upload a `-project.zip`, the repository ZIP, or the combined family bundle.**
Those contain editable sources and reference boards, so the intended manufacturing files are ambiguous.
''')
    family_upload=FAMILY/'JLCPCB_UPLOAD';family_upload.mkdir(exist_ok=True)
    (family_upload/upload_name).write_bytes(payload)
    envelope=f'{m["hp"]} HP envelope' if slug!='chordseq' else 'custom width, requiring 33 HP of rack space'
    readme=f'''# {title} / MODUL.ARCORE panel / Rev J1

Fabrication artwork in the Gargler / Blanks de dingue visual language.
JLCPCB Gold hatch: black solder mask, exposed ENIG gold and white legends.
The front signature follows the three-dot/trace MODUL.ARCORE mark from Blanks de dingue.
Circuit credits **{m["credits"]}** are visible in white ink on both faces.
The rear carries white identification only, with no copper artwork.

## Upload to JLCPCB

**[Download {upload_name}](../JLCPCB_UPLOAD/{upload_name})** and upload it intact, one design per order. Use **Replace File** on an existing order.

This contains exactly seven Gerber layers and one metric Excellon file, with all holes non-plated. It is identical to [the validated Gerber ZIP](release/{name}-gerbers.zip).

**Do not upload `-project.zip`, the repository ZIP or a combined family bundle.** Editable packages contain source files and reference boards; they are not factory uploads. JLCPCB needs the [Gerber and drill files](https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-9) for this panel only.

## Preview, verification and editing

- **Editable project:** [KiCad project](release/kicad/{name}.kicad_pro), with the `.kicad_pcb` alongside it.
- **Actual-size fit template:** [A4 PDF](release/output/pdf/{name}-1to1.pdf), front art and drill geometry at 1:1.
- **Exported-layer render:** [{slug}-gerber-proof.png](release/{slug}-gerber-proof.png).
- **Validation:** [checks.json](release/checks.json), [KiCad DRC](release/drc.json), [drill report](release/drill-report.txt), [checksums](release/SHA256SUMS.txt).
- **Source archive — do not upload to JLCPCB:** [{name}-project.zip]({name}-project.zip), including fabrication files, sources, reference boards and browser artwork.
- **Interactive preview:** [PanelDesign](../PanelDesign/{slug}-modularcore.html). Self-contained HTML with fitted/artwork modes and hole overlay. The artwork comes from the re-read Gerbers; hardware is illustrative.

## Mechanical definition

Panel: **{m['width_mm']:.5f} × {m['height_mm']:.5f} mm**, {envelope}; {len(m['holes'])} holes.
Mount centres: X = {mounts[0]:.5f} / {mounts[-1]:.5f} mm; Y = 3.00000 / 125.50000 mm in the panel lower-left coordinate convention.
`reference/mechanics.json` and `release/hole-map.json` use the upper-left origin, X right and Y down. Source archives and layout tables are preserved in `reference/`.

{notes}

| Feature | Diameter (mm) | Count |
| --- | ---: | ---: |
{table}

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

The source drawing is `reference/source-artwork.svg`; `reference/identity.svg` replaces the footer and supplies the rear signature and credits. Both are outlined. `reference/identity.json` records the expected lettering. Minimum-feature cleanup is applied before export. `PanelDesign/{slug}-artwork.svg` and the fitted preview show the final manufacturing geometry, not an earlier sketch.

The builder requires zero KiCad DRC violations. It then extracts the upload ZIP and re-reads every Gerber and the Excellon file with Gerbonara. It verifies:

- the outline, all {len(m['holes'])} hole positions and diameters, and non-plated metadata;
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

Requires Python 3.12, KiCad CLI (validated with {checks['kicad_version']}) and the Cairo shared library. From `PanelFab`:

```sh
uv run --python 3.12 --no-project --with-requirements source/requirements.txt python source/build.py --output /tmp/{slug}-rebuild
```

The builder finds `kicad-cli` on PATH, with a fallback to the macOS KiCad application; override with `--kicad-cli` if required. Omit `--output` to replace the generated `release` after all checks pass. It also regenerates sibling `PanelDesign` previews; preserve manual edits first. Source circuit boards and Gerbers are never modified.

`source/design.py` generates the original outlined SVGs; `source/identity.py` regenerates the signature and credits. Both use macOS DIN Condensed Bold. The font is **not** required to rebuild the supplied fabrication artwork, PDFs or previews. The board and SVGs contain outlined lettering. `geometry.py` and the SVG parser are adapted from the sibling Blanks de dingue/Gargler pipeline.

The project archive is a delivery snapshot; run the builder and repackage deliberately after edits. KiCad export timestamps can change archive hashes without changing physical geometry. Circuit provenance remains TOIL; original documentation is preserved in `reference/`.
'''
    (fab/'README.md').write_text(readme)
    (fab/'.gitignore').write_text('__pycache__/\n*.pyc\nprepared-preview.png\ntmp/\n')
    (root/'PanelDesign/README.md').write_text(f'''# {m['title']} panel

Open [{slug}-modularcore.html]({slug}-modularcore.html) for the standalone browser preview. Toggle fitted hardware, bare artwork and hole overlay.

- `{slug}-artwork.svg` / `.png`: final exported geometry, portable outlined lettering.
- `{slug}-fitted.svg`: same artwork with illustrative 12.6 mm knobs, jack nuts and screws.
- `{slug}-source-artwork.svg`: editable original design before manufacturing cleanup.
- `hole-map.json`: coordinates in millimetres, upper-left origin.

Fabrication files, source verification and mechanical decisions are documented in [PanelFab](../PanelFab/README.md). Colours and hardware appearance are illustrative. No physical panel has been fabricated yet.
''')
    with (root/'PanelDesign/README.md').open('a') as out:
        out.write(f'\n`{slug}-fitted.png` is a browser-rendered PNG of the final SVG with illustrative hardware. Browser checks are recorded in `browser-checks.json`.\n')
    if slug=='chordseq':
        with (fab/'README.md').open('a') as out:
            out.write('\n## ChordSeq provenance\n\nThis package is for the **Thonk** control board. The layout and hole-type corrections are checked against all 65 component footprints, with details in `source_verification` inside the validation receipt. The original source panel is preserved unchanged in `reference/`. See `reference/hardware-sources.md` for the build photo, part drawing and firmware links. The original Arduino sequencer is by [TimMJN](https://github.com/TimMJN/Arduino-Sequencer); TOIL extended it to three CV voices.\n')
    files=[p for p in root.rglob('*') if deliverable(p)]
    project=fab/(name+'-project.zip')
    archive(project,files,root)
    rows.append(dict(module=title,slug=slug,repository=m['repository'],hp=m['hp'],format=m.get('format_label',f'{m["hp"]} HP'),release_name=name,upload_name=upload_name,upload_sha256=hashlib.sha256(payload).hexdigest(),holes=len(m['holes']),width_mm=m['width_mm'],height_mm=m['height_mm'],drc_violations=0,credits=m['credits'],identity_checks=checks['validation']['identity'],source_notes=m['notes'],project_sha256=hashlib.sha256(project.read_bytes()).hexdigest()))
    print(f'{m["title"]}: packaged {len(files)} files',flush=True)

family_page(FAMILY)
pdf_folder=FAMILY/'output/pdf';pdf_folder.mkdir(parents=True,exist_ok=True)
writer=PdfWriter()
proofs=[]
for row in rows:
    slug,name=row['slug'],row['release_name']
    reader=PdfReader(FAMILY/'modules'/slug/f'PanelFab/release/output/pdf/{name}-1to1.pdf')
    proofs.extend(page.get_contents().get_data() for page in reader.pages)
    writer.append(reader)
writer.add_metadata({'/Title':'MODUL.ARCORE - Gargler, CLONK, WaveFolder, WaveFreaker, RAT, ChordSeq - 1:1 fit proofs','/Author':'MODUL.ARCORE / TOIL / TimMJN'})
writer._root_object[NameObject('/ViewerPreferences')]=DictionaryObject({NameObject('/PrintScaling'):NameObject('/None')})
combined=pdf_folder/'modularcore-family-1to1.pdf'
writer.write(combined)
merged=PdfReader(combined)
assert len(merged.pages)==len(proofs)==7
assert merged.trailer['/Root']['/ViewerPreferences']['/PrintScaling']=='/None'
assert all(page.get_contents().get_data()==content for page,content in zip(merged.pages,proofs))
(FAMILY/'checks.json').write_text(json.dumps({'revision':'J1','modules':rows,'total_holes':sum(x['holes'] for x in rows),'physical_fit_verified':False,'finish':'JLCPCB gold hatch / black mask / ENIG / white ink'},indent=2)+'\n')
readme='''# MODUL.ARCORE / JLCPCB panel family

Six fabrication projects following the Gargler / Blanks de dingue style.
Open [modularcore-family.html](modularcore-family.html) for the self-contained preview. The final artwork comes from independently re-read Gerbers.
See the ordinary [PNG preview](modularcore-family.png) or print the [seven-page 1:1 proof](output/pdf/modularcore-family-1to1.pdf) at 100%. ChordSeq uses two A4 sheets to preserve its full 165 mm width.

## Upload these files to JLCPCB

Download the matching **UPLOAD** ZIP below and upload it intact, one design per order. For an existing order, use **Replace File**.
Each ZIP contains only seven Gerber layers and one drill file. The panel artwork and geometry are unchanged from the validated Rev J1 release.

**Do not upload an editable `-project.zip`, the repository ZIP, or a combined family bundle.** These contain sources and reference boards, not a single unambiguous production file set.

| Module | Format | JLCPCB upload | Fit proof |
| --- | ---: | --- | --- |
'''
for row in rows:
    slug=row['slug'];base=f'modules/{slug}/PanelFab';name=row['release_name']
    readme+=f'| {row["module"]} | {row["format"]} | [{row["upload_name"]}](JLCPCB_UPLOAD/{row["upload_name"]}) | [1:1 PDF]({base}/release/output/pdf/{name}-1to1.pdf) |\n'
readme+='''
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
'''
for row in rows:
    readme+=f'| {row["module"]} | [Project ZIP](modules/{row["slug"]}/PanelFab/{row["release_name"]}-project.zip) |\n'
readme+='''
[Batch download of the six upload ZIPs](modularcore-jlcpcb-revJ1-gerbers.zip): extract this outer bundle first, then upload one `UPLOAD-…-RevJ1.zip` per order.

</details>

`source/prepare_jlcpcb.py` refreshes all six staged builders and their outlined signatures. The original source drawings and mechanical references are preserved. `source/package_family.py` packages validated releases and byte-identical upload copies. Each module's own `PanelFab/source/build.py` can rebuild independently from its preserved references.
'''
(FAMILY/'README.md').write_text(readme)
(FAMILY/'JLCPCB_UPLOAD/README.md').write_text('''# JLCPCB upload files

Upload one matching ZIP intact per design. On an existing order, use **Replace File**.
Each contains exactly seven Gerber files and one non-plated Excellon drill file.
The ZIPs are byte-identical to the validated Rev J1 manufacturing releases.

| Module | Upload this file |
| --- | --- |
'''+''.join(f'| {row["module"]} | [{row["upload_name"]}]({row["upload_name"]}) |\n' for row in rows)+'''
Choose 2-layer FR4, 1.6 mm, 1 oz copper, black solder mask, white silkscreen and ENIG gold. No stencil or assembly.
Do not upload an editable project archive, a repository download, or a combined bundle. If you downloaded the batch bundle, extract it first and select one `UPLOAD-…-RevJ1.zip`.
''')
(FAMILY/'.gitignore').write_text('__pycache__/\n*.pyc\nprepared-family.png\nreference/contact.png\ntmp/\n')
files=[p for p in (FAMILY/'modules').rglob('*') if deliverable(p)]
files += [FAMILY/'modules'/row['slug']/'PanelFab'/(row['release_name']+'-project.zip') for row in rows]
files += [FAMILY/'README.md',FAMILY/'checks.json',FAMILY/'modularcore-family.html',FAMILY/'reference/jlcpcb-process.json',FAMILY/'reference/jlcpcb-gold-hatch.py']
files += [p for p in (FAMILY/'source').rglob('*') if deliverable(p)]
files += [p for p in (FAMILY/'JLCPCB_UPLOAD').iterdir() if p.is_file()]
files += [combined]
files += [p for p in [FAMILY/'modularcore-family.png',FAMILY/'browser-checks.json'] if p.exists()]
archive(FAMILY/'modularcore-panels-revJ1-projects.zip',files,FAMILY)
print('Family package complete.',flush=True)

# Convenience download: one unchanged upload ZIP per module. Extract first.
archive(FAMILY/'modularcore-jlcpcb-revJ1-gerbers.zip',
        [FAMILY/'JLCPCB_UPLOAD'/row['upload_name'] for row in rows]+[FAMILY/'JLCPCB_UPLOAD/README.md'],FAMILY/'JLCPCB_UPLOAD')
