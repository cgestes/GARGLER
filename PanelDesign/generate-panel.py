#!/usr/bin/env python3
"""Gargler / MODUL.ARCORE visual study. Requires fonttools; no CAD files changed.

Mechanical geometry is read from the repository's HP-panel Gerbers. All SVG
coordinates are millimetres. DIN lettering is outlined for portable previews.
Run with Python plus fonttools. Render PNGs in a browser to preserve SVG masks.
"""
from pathlib import Path
from math import sin, cos, pi, exp
from html import escape
import json
import re
import zipfile
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BLACK, COPPER, GOLD, WHITE = '#101112', '#b7663e', '#f2c168', '#f7f5eb'
FONT = Path('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf')
font = TTFont(FONT)
glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
units = font['head'].unitsPerEm

with zipfile.ZipFile(ROOT / 'GerberFiles/Gerber_Panel_HP.zip') as archive:
    drill = archive.read('Drill_NPTH_Through.DRL').decode()
    outline = archive.read('Gerber_BoardOutlineLayer.GKO').decode()
outline_xy = [(int(x)/100000, int(y)/100000)
              for x, y in re.findall(r'X(-?\d+)Y(-?\d+)D0[12]', outline)]
x0, y0 = min(p[0] for p in outline_xy), min(p[1] for p in outline_xy)
W = max(p[0] for p in outline_xy) - x0
H = max(p[1] for p in outline_xy) - y0
CX = 37.5 - x0
diameters = {n: float(d) for n, d in re.findall(r'T(\d+)C([\d.]+)', drill)}
holes, tool = [], None
kinds = {'01': 'led', '02': 'mount', '03': 'button',
         '04': 'jack', '05': 'toggle', '06': 'pot'}
for entry in drill.splitlines():
    if re.fullmatch(r'T\d+', entry):
        tool = entry[1:]
    elif m := re.fullmatch(r'X(\d+)Y(\d+)', entry):
        holes.append(dict(x=int(m[1])/1000-x0, y=H-int(m[2])/1000,
                          diameter=diameters[tool], kind=kinds[tool]))
assert len(holes) == 39

def n(v):
    return f'{v:.4f}'.rstrip('0').rstrip('.')

def path(d, stroke=GOLD, width=.3, fill='none', extra=''):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{n(width)}" fill="{fill}" {extra}/>'

def line(x1, y1, x2, y2, col=GOLD, width=.3):
    return path(f'M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}', col, width)

def circle(x, y, r, col=GOLD, width=.3, fill='none', extra=''):
    return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" stroke="{col}" stroke-width="{n(width)}" fill="{fill}" {extra}/>'

def rect(x, y, w, h, fill=BLACK, col='none', width=0, r=0):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(r)}" fill="{fill}" stroke="{col}" stroke-width="{n(width)}"/>'

def label(txt, x, y, size, col=WHITE, target=None):
    """Outline text; x is its centre and y its baseline."""
    pieces, advance = [], 0
    for ch in txt:
        name = cmap.get(ord(ch), '.notdef')
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(pen)
        pieces.append(f'<path transform="translate({advance} 0)" d="{pen.getCommands()}"/>')
        advance += glyphs[name].width
    sy = size/units
    sx = target/advance if target else sy
    return (f'<g aria-label="{escape(txt)}" fill="{col}" stroke="none" '
            f'transform="translate({n(x-advance*sx/2)} {n(y)}) scale({n(sx)} {n(-sy)})">'
            + ''.join(pieces) + '</g>')

def curve(fn, count=180, closed=False):
    points = [fn(j/count) for j in range(count+1)]
    return ''.join(('M' if j == 0 else 'L') + f'{n(x)} {n(y)}'
                   for j, (x, y) in enumerate(points)) + ('Z' if closed else '')

def polar(cx, cy, r, a):
    return cx+r*cos(a), cy+r*sin(a)

def screw(x, y, r=.7):
    return circle(x, y, r, GOLD, .22, BLACK) + line(x-r*.45, y+r*.45, x+r*.45, y-r*.45, GOLD, .19)

def art(prefix, fitted=False):
    p = prefix
    defs = f'''<defs>
      <radialGradient id="{p}knob" cx="35%" cy="25%"><stop stop-color="#36383a"/><stop offset=".8" stop-color="#18191b"/><stop offset="1" stop-color="#090a0b"/></radialGradient>
      <linearGradient id="{p}metal" x2="1" y2="1"><stop stop-color="#efeee8"/><stop offset=".22" stop-color="#8d8e8a"/><stop offset=".48" stop-color="#d8d9d3"/><stop offset=".73" stop-color="#62655f"/><stop offset="1" stop-color="#b5b7af"/></linearGradient>
      <radialGradient id="{p}amber"><stop stop-color="#fff5c3"/><stop offset=".45" stop-color="#ffd171"/><stop offset="1" stop-color="#bc651c"/></radialGradient>
    '''
    # Actual drills cut through the entire graphic, with no repositioning.
    cutouts = ''.join(circle(h['x'], h['y'], h['diameter']/2, 'none', 0, 'black') for h in holes)
    defs += f'<mask id="{p}cut"><rect width="100%" height="100%" fill="white"/>{cutouts}</mask>'
    # Clear generous quiet zones around the LED lenses and control labels.
    quiet = ''.join(circle(h['x'], h['y'], 2.25, 'none', 0, 'black') for h in holes if h['kind']=='led')
    quiet += circle(CX, 34.5, 5.1, 'none', 0, 'black')
    quiet += rect(CX-12.4, 32.7, 7.6, 3.5, 'black') + rect(CX+4.8, 32.7, 7.6, 3.5, 'black')
    defs += f'<mask id="{p}quiet"><rect width="100%" height="100%" fill="white"/>{quiet}</mask></defs>'
    s = rect(0, 0, W, H)
    s += label('GARGLER', CX, 11.6, 8.6, WHITE, 31.7)
    s += label('ORDER IS A PHASE', CX, 15.05, 2.55, GOLD, 26.1)
    # Small corner marks, shared with the industrial blank family.
    for x, side in [(4.8, 1), (W-4.8, -1)]:
        s += path(f'M{n(x)} 12.5V8H{n(x+side*7.7)}', COPPER, .28)
        for i in range(3):
            s += circle(x+side*(1.6+i*1.35), 10.4, .27, 'none', 0, GOLD)
    # The LED field is the machine: an engraved feedback chamber.
    cy = 34.5
    for r, col, width in [(18.45, COPPER, .27), (17.85, GOLD, .46), (16.9, COPPER, .7), (16.15, GOLD, .23)]:
        s += circle(CX, cy, r, col, width)
    for j in range(64):
        a = 2*pi*j/64
        a1, a2 = polar(CX, cy, 17.15, a), polar(CX, cy, 17.55, a)
        s += line(*a1, *a2, GOLD if j%4==0 else COPPER, .18)
    s += f'<g mask="url(#{p}quiet)">'
    for j in range(27):
        t = j/26
        def swirl(u):
            a = u*2*pi
            r = 5.7 + 9.9*t + sin(pi*t)*(1.0*sin(4*a+5*t)+.55*cos(7*a-3*t))
            return CX+r*cos(a+.16*sin(a*3+t)), cy+r*sin(a+.16*sin(a*3+t))
        s += path(curve(swirl, 220, True), GOLD if j%8==0 else WHITE if j%8<3 else COPPER, .22 if j%8 else .29)
    s += '</g>'
    for a in [pi/4, 3*pi/4, 5*pi/4, 7*pi/4]:
        sx, sy = polar(CX, cy, 18.0, a)
        s += screw(sx, sy, .68)
    s += circle(CX, cy, 4.65, GOLD, .4)
    s += circle(CX, cy, 4.0, COPPER, .25)
    s += label('LOOP', CX-8.5, 35.25, 2.1, WHITE, 5.7)
    s += label('FLOW', CX+8.5, 35.25, 2.1, WHITE, 5.7)
    for h in holes:
        if h['kind']=='led':
            s += circle(h['x'], h['y'], 1.94, GOLD, .25)
    # Tubing connects the reactor visually to a bank of four outputs.
    for sign in [-1, 1]:
        x = CX+sign*18.45
        s += path(f'M{n(x)} 34.5h{n(sign*3.0)}v16.1q0 3 {n(sign*3)} 3h{n(sign*3.4)}', COPPER, .42)
        s += path(f'M{n(CX+sign*19.7)} 33v17q0 2 {n(sign*3)} 2h{n(sign*5.1)}', GOLD, .23)
        for j in range(3):
            s += line(CX+sign*(25.0+j*1.0), 51.3, CX+sign*(25.0+j*1.0), 54.4, COPPER, .35)
    # Jacks and manual bit controls retain their original semantics.
    for x, text in [(10.5-x0,'CLOCK'), (64.5-x0,'STOP')]:
        s += label(text, x, 18.5, 2.9, WHITE)
        s += circle(x, 24.5, 5.35, GOLD, .32)
        s += circle(x, 24.5, 5.95, COPPER, .2)
    for x, text in [(10.5-x0,'IN A'), (64.5-x0,'IN B')]:
        s += label(text, x, 38.3, 2.9, WHITE)
        s += circle(x, 44.5, 5.35, GOLD, .32)
        s += circle(x, 44.5, 5.95, COPPER, .2)
    for x, text in [(25-x0,'+ ADD'), (50-x0,'DEL −')]:
        s += circle(x, 56, 3.3, GOLD, .34)
        s += circle(x, 56, 3.85, COPPER, .23)
        s += label(text, x, 61.6, 2.6, WHITE)
    # Side rails are deliberately interrupted around the input jack collars.
    for x, sign in [(4.0, 1), (W-4.0,-1)]:
        s += path(f'M{n(x)} 59V116h{n(sign*2.7)}', COPPER, .3)
        for y in [62.8, 85.3, 104.8]:
            s += line(x, y, x+sign*2, y, GOLD, .32)
    columns = [10.5-x0, 28.5-x0, 46.5-x0, 64.5-x0]
    for y, title in [(64.1, 'PORTAMENTO'), (86.1, 'ATTENUATION')]:
        s += label(title, CX, y, 2.5, WHITE, 17.7)
        s += line(6.6,y-.8,CX-11.2,y-.8,COPPER,.24)
        s += line(CX+11.2,y-.8,W-6.6,y-.8,COPPER,.24)
    for k, x in enumerate(columns):
        for y in [72.5, 95]:
            # 270-degree dial, with a quiet area below for endpoints.
            d = curve(lambda u:(x+7.65*cos((135+270*u)*pi/180), y+7.65*sin((135+270*u)*pi/180)), 80)
            s += path(d, COPPER, .28)
            for j in range(11):
                a = (135+j*27)*pi/180
                s += line(*polar(x,y,7.15,a), *polar(x,y,7.95 if j%5==0 else 7.6,a), GOLD if j%5==0 else COPPER, .24)
            s += circle(x, y, 5.45, GOLD, .3)
        # A compact bundle of flowing curves is visible between the two dials.
        for j in range(7):
            def ripple(u):
                xx=(u-.5)*12.8
                return x+xx, 82.4+(j-3)*.35 + .9*sin(xx*.6+k*1.4+j*.18)*sin(pi*u)**2
            s += path(curve(ripple, 65), GOLD if j==3 else COPPER if j<3 else WHITE, .18)
        s += rect(x-3.85, 104.35, 7.7, 3.25, GOLD, r=.15)
        s += label(f'OUT {k+1}', x, 106.8, 2.7, BLACK, 5.7)
        s += circle(x, 113.5, 5.35, GOLD, .38)
        s += circle(x, 113.5, 5.95, COPPER, .22)
        for j in [-1,0,1]:
            s += line(x+j*.8,108.1,x+j*.8,107.8,GOLD,.25)
    # Same discreet signature as the approved blanks, with circuit attribution.
    s += label('MODUL.ARCORE', CX, 122.15, 3.2, WHITE, 18.3)
    for j in range(3):
        s += circle(CX-11.0, 119.4+j*1.0, .34, 'none', 0, GOLD)
    s += path(f'M{n(CX+10.4)} 121.5h1.7l1.5 -1.5', GOLD, .25)
    s += circle(CX+14,119.7,.45,GOLD,.25)
    s += label('TOIL CIRCUIT / 16 HP', CX, 126.0, 1.7, COPPER, 19.3)
    # Mounts are circular because the existing HP Gerber uses circular holes.
    for h in holes:
        if h['kind']=='mount':
            s += circle(h['x'], h['y'], 2.15, COPPER, .28)
    graphic = f'<g mask="url(#{p}cut)" stroke-linecap="round" stroke-linejoin="round">{s}</g>'
    if fitted:
        hardware = ''
        led_index, pot_index = 0, 0
        for h in holes:
            x,y,kind = h['x'],h['y'],h['kind']
            hardware += f'<g class="component {kind}"><title>{escape(kind.title())}</title>'
            if kind=='jack':
                hardware += circle(x,y+.3,4.7,'none',0,'#080909')
                pts = [polar(x,y,4.5,pi/6+i*pi/3) for i in range(6)]
                hardware += path('M'+'L'.join(f'{n(a)} {n(b)}' for a,b in pts)+'Z','#7e817b',.15,f'url(#{p}metal)')
                hardware += circle(x,y,3.55,'#363a34',.26,'#caccc4')
                hardware += circle(x,y,2.95,'#f3f1e7',.18,'#565952')
                hardware += circle(x,y,2.35,'#171a17',.38,'#080909')
                hardware += path(f'M{n(x-1.6)} {n(y-.4)}q-.15 -1.1 .9 -1.4','#85857b',.2)
            elif kind=='pot':
                hardware += circle(x,y+.4,6.65,'none',0,'#050606')
                hardware += circle(x,y,6.3,'#444642',.18,f'url(#{p}knob)')
                for j in range(36):
                    a=j*pi/18
                    hardware += line(*polar(x,y,5.75,a),*polar(x,y,6.14,a),'#3b3d39',.15)
                hardware += circle(x,y,5.32,'#484a45',.16,'#222425')
                hardware += circle(x,y,4.65,'#131515',.15,'#27292a')
                a=[-2.1,-.8,-1.3,-2.5,-1.55,-.4,-1.0,-2.3][pot_index]
                hardware += line(*polar(x,y,3.45,a),*polar(x,y,5.65,a),WHITE,.48)
                pot_index+=1
            elif kind=='led':
                lit=led_index in [0,2,3,6,9,10,13,15]
                hardware += circle(x,y,1.51,'#4e3318',.12, '#5b351c')
                hardware += circle(x,y,1.28,'none',0,f'url(#{p}amber)' if lit else '#51311d',f'class="led-lens" data-led="{led_index}"')
                hardware += circle(x-.35,y-.4,.35,'none',0,'#fff1c1', 'opacity=".7"' if lit else 'opacity=".16"')
                led_index+=1
            elif kind=='button':
                hardware += circle(x,y,2.6,'#70716a',.19,'#101212')
                hardware += circle(x,y,2.1,'#494c46',.2,'#30342d')
                hardware += circle(x-.35,y-.45,1.25,'none',0,'#383d35')
            elif kind=='toggle':
                pts=[polar(x,y,3.7,pi/6+i*pi/3) for i in range(6)]
                hardware+=path('M'+'L'.join(f'{n(a)} {n(b)}' for a,b in pts)+'Z','#73756f',.2,f'url(#{p}metal)')
                hardware+=circle(x,y,2.45,'#40433c',.3,'#777c72')
                hardware+=circle(x,y,1.55,'#151713',.4,'#191b17')
                hardware+=path(f'M{n(x-.4)} {n(y-.95)}l3.35 -.3q1.6 1.1 .15 2.2l-3.5 -.15Z','#81857a',.2,f'url(#{p}metal)')
            elif kind=='mount':
                hardware+=circle(x,y,2.65,'#7c8079',.15,f'url(#{p}metal)')
                hardware+=circle(x,y,1.85,'#777c73',.2,'#acb0a5')
                hardware+=line(x-.9,y,x+.9,y,'#35392f',.45)
                hardware+=line(x,y-.9,x,y+.9,'#35392f',.45)
            hardware+='</g>'
        graphic+=f'<g class="hardware" stroke-linecap="round" stroke-linejoin="round">{hardware}</g>'
    overlay=''
    for h in holes:
        x,y=h['x'],h['y']
        overlay+=circle(x,y,h['diameter']/2,'#62f4d0',.18)
        overlay+=line(x-1,y,x+1,y,'#62f4d0',.15)+line(x,y-1,x,y+1,'#62f4d0',.15)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(W)}mm" height="{n(H)}mm" '
            f'viewBox="0 0 {n(W)} {n(H)}" class="panel" role="img" aria-label="Gargler: {"fitted concept" if fitted else "panel artwork"}">'
            '<title>GARGLER — Order is a phase</title>'
            '<desc>MODUL.ARCORE panel concept. All 39 drill positions match the supplied 16 HP panel Gerber. Finish and hardware are illustrative.</desc>'
            +defs+graphic+f'<g class="drill-overlay" style="display:none">{overlay}</g></svg>')

flat, fitted = art('art-',False), art('fit-',True)
(HERE/'gargler-artwork.svg').write_text(flat)
(HERE/'gargler-fitted.svg').write_text(fitted)
(HERE/'hole-map.json').write_text(json.dumps(dict(width_mm=W,height_mm=H,origin='top-left',source='GerberFiles/Gerber_Panel_HP.zip',holes=holes),indent=2)+'\n')
template=(HERE/'preview-template.html').read_text()
(HERE/'gargler-modularcore.html').write_text(template.replace('<!-- FITTED -->',fitted).replace('<!-- ARTWORK -->',flat))
print(f'Generated 2 outlined SVGs, standalone HTML and 39-hole map: {W:.5f} × {H:.5f} mm.')
