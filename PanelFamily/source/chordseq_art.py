"""Eight mechanical lanes and three woven CV voices for the ChordSeq panel."""
from math import sin,pi
from design import BLACK,CU,GOLD,WHITE,Lettering,n,path,line,circle,rect,curve,polar


def legends(m):
    result=[]
    for h in m['holes']:
        x,y,k=h['x'],h['y'],h['kind']
        if k=='Pot':result.append((h['label'].split(' / ')[0],x,y+9.3,3.0,WHITE,8))
        elif k=='LED' and y<20:result.append((f'{h["step"]:02d}',x+5.0,y+1.0,2.95,GOLD,3.8))
        elif k=='Jack' and y<100:result.append((h['label'],x,y-5.7,2.8,WHITE,6))
        elif h['label']=='RND':result.append(('RND',x,y-5.6,2.9,WHITE,6))
        elif y==112 and k in ['Jack','Toggle','Button']:
            result.append((h['label'],x,119.6,3.0,WHITE,9.3))
    result.append(('GATE',82.5,102.7,2.65,WHITE,7.7))
    return result


def artwork(m):
    w,h=m['width_mm'],m['height_mm'];t=Lettering();texts=legends(m)
    quiet=rect(0,0,w,h,'white')+rect(0,0,w,14.7,'black')+rect(0,85,w,h-85,'black')
    for hole in m['holes']:
        radius={'Pot':8.65,'Jack':5.0,'Toggle':4.8,'Button':3.7,'LED':3.1,'Mount':3}[hole['kind']]
        quiet+=circle(hole['x'],hole['y'],radius,'none',0,'black')
    for txt,x,y,size,col,mw in texts:quiet+=rect(x-mw/2-.45,y-size*.77-.4,mw+.9,size*.77+.9,'black')
    bg=''
    # Three colour accents run through a regular strand field between CV rows.
    for band,y in enumerate([35.6,60.6]):
        for j in range(10):
            pts=[]
            for i in range(401):
                x=4.8+(w-9.6)*i/400
                yy=y+j*.50+1.02*sin((x-12.5)*pi/20)+.25*sin(x*pi/10+band*pi)
                pts.append((x,yy))
            bg+=path(curve(pts),GOLD if j in [0,5,9] else WHITE if j in [2,7] else CU,.23 if j in [0,5,9] else .215)
    # Narrow upright rails expose the eight lanes without reducing knob space.
    for j in range(7):
        x=22.5+20*j
        for offset in [-.55,.55]:bg+=line(x+offset,16,x+offset,82,CU,.23)
        for y in [35.8,60.8]:
            bg+=circle(x,y,1.1,GOLD,.27)
            bg+=line(x-.48,y,x+.48,y,GOLD,.23)
    for x,sign in [(2.6,1),(162.4,-1)]:
        bg+=line(x,17,x,81,CU,.30)
        for y in [23.5,48.5,73.5]:bg+=line(x,y,x+sign*2,y,GOLD,.34)
    s=rect(0,0,w,h)+'<g mask="url(#quiet)">'+bg+'</g>'
    s+=t.label('CHORDSEQ',82.5,7.0,7.0,WHITE,36)
    s+=t.label('8 STEPS',29,6.6,2.75,CU,16)+t.label('3 VOICES',136,6.6,2.75,CU,16)
    for hole in m['holes']:
        x,y,k=hole['x'],hole['y'],hole['kind']
        if k=='Pot':
            s+=path(curve([polar(x,y,7.9,(135+i*3)*pi/180) for i in range(91)]),CU,.26)
            s+=circle(x,y,5.45,GOLD,.27)
            for j in range(11):
                a=(135+j*27)*pi/180
                s+=line(*polar(x,y,7.15,a),*polar(x,y,8.15 if j%5==0 else 7.65,a),GOLD if j%5==0 else CU,.25)
        elif k=='Jack':
            s+=circle(x,y,4.55,GOLD,.29)
            if hlabel:=hole.get('label'):
                if hlabel in ['CV 1','CV 2','CV 3','GATE'] or hlabel.startswith('G') and y<100:
                    s+=path(curve([polar(x,y,5.0,(200+i*3.5)*pi/180) for i in range(41)]),CU,.24)
        elif k=='Toggle':s+=circle(x,y,4.25,GOLD,.30)
        elif k=='Button':s+=circle(x,y,3.4,GOLD,.28)+circle(x,y,3.9,CU,.24)
        elif k=='LED':
            s+=circle(x,y,2.4,GOLD,.25)
            if y<20:s+=circle(x,y,2.92,CU,.24)
        else:s+=circle(x,y,2.16,CU,.26)
    # The gate bank and global controls form separate, readable bands.
    s+=path('M5.8 87.6V106.4H159.2V87.6',CU,.25)
    for x in [32.5,54.1,75.7,86.5,108.1,129.7,151.3]:
        # Small separator ticks stay in the footer, clear of nuts and legends.
        s+=line(x,121.3,x,122.4,CU,.23)
    for txt,x,y,size,col,mw in texts:s+=t.label(txt,x,y,size,col,mw)
    s+=t.label('MODUL.ARCORE',30.5,126.0,3.6,WHITE,24)
    s+=t.label('MOTION IN HARMONY',82.5,125.9,2.75,GOLD,29)
    s+=t.label('TOIL / TIMMJN / THONK',135,125.9,2.65,CU,31)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">'
            '<title>CHORDSEQ / Motion in harmony / Thonk</title>'
            f'<defs><mask id="quiet">{quiet}</mask></defs><g stroke-linecap="round" stroke-linejoin="round">{s}</g></svg>')
