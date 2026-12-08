# Option 6 print files: left glass = frosted logo shape, right glass = QR / BOOK A POD / name / logo.
# Units: inches, origin = top-left corner of each glass pane (full pane, incl. the part under the frame).
# Usage: python3 build_option6.py <fonts_dir>   (fonts_dir holds inter.ttf)
import sys,os,json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from shapely.geometry import box
from shapely import affinity
# Panel module from the vendor drawing (incl. black frame + seal): 23.03 x 83.86.
# Black frame + seal measured on the drawing (inside edge of the black band): outer side 1.74, middle side 1.46, top 1.88, bottom 1.88.
PW,PH=23.03,83.86;FO,FM,FT,FB=1.74,1.46,1.88,1.88
W,H=round(PW-FO-FM,2),round(PH-FT-FB,2)   # artboard = clear glass inside the black frame
O,INK='#F26A1B','#1a1a1a'
FONT=TTFont(os.path.join(sys.argv[1],'inter.ttf'))
def tw(t,size):c=FONT.getBestCmap();hm=FONT['hmtx'];return sum(hm[c[ord(ch)]][0] for ch in t)*size/FONT['head'].unitsPerEm
def text(t,size,x,y,anchor='start',fill=INK):
    c=FONT.getBestCmap();gs=FONT.getGlyphSet();hm=FONT['hmtx'];sc=size/FONT['head'].unitsPerEm
    if anchor=='middle':x-=tw(t,size)/2
    out=[]
    for ch in t:
        g=c[ord(ch)];p=SVGPathPen(gs);gs[g].draw(TransformPen(p,(sc,0,0,-sc,x,y)));out.append(p.getCommands());x+=hm[g][0]*sc
    return f'<path fill="{fill}" d="{" ".join(out)}"/>'
def rr(x,y,w,h,r):return f'M{x+r},{y} h{w-2*r} a{r},{r} 0 0 1 {r},{r} v{h-2*r} a{r},{r} 0 0 1 -{r},{r} h-{w-2*r} a{r},{r} 0 0 1 -{r},-{r} v-{h-2*r} a{r},{r} 0 0 1 {r},-{r}z'
def mark(x,y,s):return f'<path fill-rule="evenodd" fill="{O}" d="{rr(x,y,s,s,s*.36)} {rr(x+s*.25,y+s*.25,s*.5,s*.5,s*.11)}"/>'
QR=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','qr.txt')).read().strip().split('|')
import re as _re
from shapely.ops import unary_union
def qr(cx,top,s):
    # modules merged into ONE path (no seams between squares), exact module size
    n=int(QR[1]);p=s*.06;q=s-2*p;m=q/n;x0,y0=cx-s/2+p,top+p
    cells=[box(x0+float(a)*m,y0+float(b)*m,x0+(float(a)+1)*m,y0+(float(b)+1)*m) for a,b in _re.findall(r'x="([\d.]+)" y="([\d.]+)"',QR[0])]
    u=unary_union(cells).buffer(0)
    k=.06  # black outline 0.12" centred on the tile edge, as in the approved mockup (drawn as a filled ring, not a live stroke)
    return f'<path fill="{INK}" fill-rule="evenodd" d="{rr(cx-s/2-k,top-k,s+2*k,s+2*k,s*.05+k)} {rr(cx-s/2+k,top+k,s-2*k,s-2*k,s*.05-k)}"/><path fill="#ffffff" d="{rr(cx-s/2+k,top+k,s-2*k,s-2*k,s*.05-k)}"/><path fill="#000" fill-rule="evenodd" d="{poly_d(u)}"/>'
def poly_d(g):
    gs=getattr(g,'geoms',[g]);d=[]
    for p in gs:
        for ringc in [p.exterior,*p.interiors]:
            c=list(ringc.coords);d.append('M'+' L'.join(f'{x:.4f},{y:.4f}' for x,y in c)+'Z')
    return ' '.join(d)
def svg(body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}in" height="{H}in" viewBox="0 0 {W} {H}">{body}</svg>'
# visible glass inside the frame (from the vendor drawing): .87" outer side, .59" mullion side, 1.38" top, 1.18" bottom
spec={}
# ---------- LEFT GLASS: frosted logo shape (one contour-cut piece) ----------
s,deg=50,10;r=.36*s
outer=box(-s/2+r,-s/2+r,s/2-r,s/2-r).buffer(r,quad_segs=64)
ri=.11*s;inner=box(-.25*s+ri,-.25*s+ri,.25*s-ri,.25*s-ri).buffer(ri,quad_segs=64)
ring=affinity.rotate(outer.difference(inner),deg,origin=(0,0))
ring=affinity.translate(ring,W-1-ring.bounds[2],44.2-FT)   # same height as approved; curved side 1" clear of the black middle frame   # curved side 1" clear of the mullion frame
ring=ring.intersection(box(0,0,W,H))        # straight cut flush against the black left frame
FROST='#A9B3BC'   # stands for frosted / etched-glass vinyl (single colour, not printed)
open('left.svg','w').write(svg(f'<path fill="{FROST}" fill-rule="evenodd" d="{poly_d(ring)}"/>'))
b=ring.bounds;spec['left']=dict(bbox=[round(v,2) for v in b],w=round(b[2]-b[0],2),h=round(b[3]-b[1],2))
# ---------- RIGHT GLASS: QR / BOOK A POD / name (reads upward) / logo ----------
cx=W/2                                      # centred between the black frame edges
ft,fb,q,lg=18.1-FT,70.3-FT,11.2,8.2   # same heights from the floor as approved
out=[qr(cx,ft,q)]
bw=12.4;bs=bw/tw('BOOK A POD',1);bb=ft+q+3.3;out.append(text('BOOK A POD',bs,cx,bb,'middle'))
nb=fb-lg-2.4;nt=ft+q+3.3+3.4;L=nb-nt;ws=L/tw('Pod Rentals',1);band=1.88*ws;x1=cx-band/2+.73*ws
out.append(f'<g transform="translate({x1},{nb}) rotate(-90)">{text("Workspace",ws,0,0)}{text("Pod Rentals",ws,0,1.15*ws)}</g>')
out.append(mark(cx-lg/2,fb-lg,lg))
open('right.svg','w').write(svg(''.join(out)))
spec['right']=dict(cx=round(cx,2),qr_top=ft,qr=q,bap_w=bw,bap_cap=round(.727*bs,2),bap_base=round(bb,2),name_top=round(nt,2),name_bottom=round(nb,2),
                   name_len=round(L,2),name_band=round(1.15*ws+.727*ws,2),logo=lg,logo_top=round(fb-lg,2),logo_bottom=fb)
json.dump(spec,open('spec.json','w'),indent=1);print(json.dumps(spec,indent=1))
