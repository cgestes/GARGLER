"""ChordSeq Thonk source geometry and control-PCB footprint cross-check."""
import re
from collections import Counter
from zipfile import ZipFile
from mechanics import read_panel


def corrected(source):
    """The supplied panel swaps the RESET and FLIP jack/button diameters."""
    rows=[dict(h) for h in source['holes']]
    edits=[]
    for h in rows:
        if h['y']==112 and h['x'] in [33.9,44.7,55.5,66.3]:
            old=h['diameter'];h['kind']='Jack' if h['x'] in [33.9,55.5] else 'Button'
            h['diameter']=6.101 if h['kind']=='Jack' else 5.101
            edits.append(dict(x_mm=h['x'],source_y_mm=16.5,old_diameter_mm=old,new_diameter_mm=h['diameter'],reason='RESET/FLIP jack-button ordering confirmed by Thonk footprints and original build photograph.'))
        elif h['kind']=='Toggle' and h['x']==82.5:
            assert abs(h['y']-91)<.00001
            h['y']=90.9
            edits.append(dict(x_mm=82.5,old_source_y_mm=37.5,new_source_y_mm=37.6,reason='RND centre follows the Thonk PCB slot pattern, 0.1 mm above the layout table.'))
    assert len(edits)==5
    return rows,edits


def pcb_components(path):
    with ZipFile(path) as z:drill=z.read('Drill_PTH_Through.DRL').decode()
    def tool(number):
        block=drill.split('\nT'+number+'\n')[1].split('\nT')[0]
        hits=[]
        for line in block.splitlines():
            mat=re.fullmatch(r'X(-?\d+)Y(-?\d+)(?:G85X(-?\d+)Y(-?\d+))?',line)
            if not mat:continue
            x,y=int(mat[1])/1000,int(mat[2])/1000
            if mat[3]:x,y=(x+int(mat[3])/1000)/2,(y+int(mat[4])/1000)/2
            hits.append((x,y))
        return hits
    def centres(hits,count):
        assert len(hits)%count==0
        return [(sum(x for x,y in hits[i:i+count])/count,sum(y for x,y in hits[i:i+count])/count)
                for i in range(0,len(hits),count)]
    # The board is viewed from behind: X is mirrored into the panel's front.
    groups={'Pot':centres(tool('09'),2),'LED':centres(tool('05'),2),
            'Jack':centres(tool('11'),2),'Toggle':centres(tool('12'),3),
            'Button':centres(tool('07')[-15:],5)}
    assert {k:len(v) for k,v in groups.items()}==dict(Pot=24,LED=10,Jack=15,Toggle=13,Button=3)
    return {k:[(73.211-x,128.5-(y+12.463)) for x,y in rows] for k,rows in groups.items()}


def verify_chordseq(root,m):
    original=read_panel(root/'reference/original-panel-gerbers.zip')
    assert (original['width_mm'],original['height_mm'])==(165,128.5)==(m['width_mm'],m['height_mm'])
    expected,edits=corrected(original)
    key=lambda rows:sorted((round(h['x'],6),round(h['y'],6),h['diameter'],h['kind']) for h in rows)
    assert key(expected)==key(m['holes'])
    assert len(m['holes'])==69
    assert Counter(h['kind'] for h in m['holes'])==Counter(dict(Pot=24,LED=10,Jack=15,Toggle=13,Button=3,Mount=4))
    pcb=pcb_components(root/'reference/control-board-thonk.zip')
    errors={}
    for kind,coords in pcb.items():
        # Match geometrically; PCB rounding can differ within nominal columns.
        remaining=[(h['x'],h['y']) for h in m['holes'] if h['kind']==kind]
        worst=0
        for x,y in coords:
            target=min(remaining,key=lambda q:(q[0]-x)**2+(q[1]-y)**2)
            worst=max(worst,abs(target[0]-x),abs(target[1]-y));remaining.remove(target)
        assert not remaining and worst<.011,(kind,worst)
        errors[kind]=round(worst,6)
    layout=(root/'reference/original-layout.md').read_text()
    assert '| 29 | 82.5 | 37.5 |' in layout
    return {'basis':'Supplied Thonk panel; every control centre and component class cross-checked against the Thonk control-PCB drill footprints.',
            'source_holes':69,'control_centres_checked':65,'pcb_max_error_by_kind_mm':errors,
            'intentional_corrections':edits,'mounting':'Original 165 mm width and custom 159 mm horizontal mounting pitch retained.'}
