# Shows the printer's proof (old left file) vs the corrected left file, both on the real clear glass.
import re
from shapely.geometry import box
from shapely import affinity
PW,PH=23.03,83.86;FO,FM,FT,FB=1.74,1.46,1.88,1.88
s,deg=50,10;r=.36*s;ri=.11*s
ring0=affinity.rotate(box(-s/2+r,-s/2+r,s/2-r,s/2-r).buffer(r,quad_segs=64).difference(box(-.25*s+ri,-.25*s+ri,.25*s-ri,.25*s-ri).buffer(ri,quad_segs=64)),deg,origin=(0,0))
clear=box(FO,FT,PW-FM,PH-FB)
def d(g):
    out=[]
    for p in getattr(g,'geoms',[g]):
        for c in [p.exterior,*p.interiors]:out.append('M'+' L'.join(f'{x:.3f},{y:.3f}' for x,y in c.coords)+'Z')
    return ' '.join(out)
def ring_at(right_x):return affinity.translate(ring0,right_x-ring0.bounds[2],44.2)
old=ring_at(21.44)            # printer's proof: right edge 21.44" from the panel edge (old file)
new=ring_at(PW-FM-1)          # corrected: 1" before the middle frame
R=re.sub(r'^<svg[^>]*>|</svg>$','',open('right.svg').read())
RED='#d2261f';GRN='#1f9d55'
def frame(x0):return (f'<g transform="translate({x0},0)"><rect width="{PW}" height="{PH}" fill="#1f1f21"/>'
                      f'<rect x="{FO if x0<30 else FM}" y="{FT}" width="{PW-FO-FM}" height="{PH-FT-FB}" fill="#e9edf1"/></g>')
def gaplabel(x0,x1,y,txt,c):
    return (f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{c}" stroke-width=".25"/>'
            f'<text x="{x1-.4}" y="{y+3.2}" font-size="2" text-anchor="end" fill="{c}" stroke="#fff" stroke-width=".6" paint-order="stroke" font-family="Inter,Arial" font-weight="800">{txt} gap</text>')
def pane_left(g,x0,gapc,gaptxt):
    clip=g.intersection(clear)
    yy=affinity.translate(clip,0,0).bounds
    return (f'<g transform="translate({x0},0)">{frame(0)[len("<g transform=\"translate(0,0)\">"):-4]}'
            f'<path fill="#a9b3bc" fill-rule="evenodd" d="{d(clip)}"/>'
            +gaplabel(clip.bounds[2],PW-FM,44.2,gaptxt,gapc)+'</g>')
X1,X2,X3=0,PW+10,2*PW+20
body=(pane_left(old,X1,RED,'0.13"')+pane_left(new,X2,GRN,'1.00"')
      +f'<g transform="translate({X3},0)">'+frame(99)[len('<g transform="translate(99,0)">'):-4]
      +f'<g transform="translate({FM},{FT})">{R}</g></g>')
T=lambda x,t,c='#1a1a1a',y=-6.2,fs=2.2,w=800:f'<text x="{x}" y="{y}" font-size="{fs}" text-anchor="middle" font-family="Inter,Arial" font-weight="{w}" fill="{c}">{t}</text>'
heads=(T(X1+PW/2,'LEFT — printer\'s proof',RED)+T(X1+PW/2,'shape 21.5" wide (old file)',RED,-3,1.9,600)
      +T(X2+PW/2,'LEFT — corrected',GRN)+T(X2+PW/2,'shape 18.83" wide (new file)',GRN,-3,1.9,600)
      +T(X3+PW/2,'RIGHT — printer\'s proof',GRN)+T(X3+PW/2,'correct, no change',GRN,-3,1.9,600))
foot=(T(X1+PW/2,'Curve almost touches the',RED,PH+3.4,1.7,600)+T(X1+PW/2,'middle frame (0.13")',RED,PH+5.6,1.7,600)
      +T(X2+PW/2,'Curve ends 1" before',GRN,PH+3.4,1.7,600)+T(X2+PW/2,'the middle frame',GRN,PH+5.6,1.7,600)
      +T(X3+PW/2,'Centred between',GRN,PH+3.4,1.7,600)+T(X3+PW/2,'the frames',GRN,PH+5.6,1.7,600))
W=3*PW+20
svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -14 {W+6} {PH+23}" width="1500">'
     f'<rect x="-3" y="-14" width="{W+6}" height="{PH+23}" fill="#fff"/>'
     +T(W/2,'Clear glass inside the black frame: 19.83" wide × 80.10" tall','#1a1a1a',-10.5,2.4,700)+heads+body+foot+'</svg>')
open('compare/proof_vs_correct.svg','w').write(svg)
