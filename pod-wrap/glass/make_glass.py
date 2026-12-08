# Glass-panel decal for the 6-person pod (side glass panel 23.03" x 83.86").
# Usage: python3 make_glass.py <fonts_dir>   -> writes glass_vertical.svg / glass_horizontal.svg (inches)
import sys,os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FD=sys.argv[1]
W,H=23.03,83.86
O='#F26A1B';INK='#2a2a2a';FROST='rgba(255,255,255,0.82)'
fonts={k:TTFont(os.path.join(FD,f)) for k,f in (('inter','inter.ttf'),('arch','archi.ttf'))}
def tw(font,t,size,track=0):
    f=fonts[font];c=f.getBestCmap();hm=f['hmtx'];u=f['head'].unitsPerEm
    return sum(hm[c[ord(ch)]][0] for ch in t)*size/u+track*size*(len(t)-1)
def text(font,t,size,x,y,anchor='start',track=0,fill=INK):
    f=fonts[font];c=f.getBestCmap();gs=f.getGlyphSet();hm=f['hmtx'];sc=size/f['head'].unitsPerEm
    w=tw(font,t,size,track);x=x-w/2 if anchor=='middle' else x;out=[]
    for ch in t:
        g=c[ord(ch)];p=SVGPathPen(gs);gs[g].draw(TransformPen(p,(sc,0,0,-sc,x,y)));out.append(p.getCommands());x+=hm[g][0]*sc+track*size
    return f'<path fill="{fill}" d="{" ".join(out)}"/>'
def size_for(font,t,width,track=0):return width/tw(font,t,1,track)
def rr(x,y,w,h,r):return f'M{x+r},{y} h{w-2*r} a{r},{r} 0 0 1 {r},{r} v{h-2*r} a{r},{r} 0 0 1 -{r},{r} h-{w-2*r} a{r},{r} 0 0 1 -{r},-{r} v-{h-2*r} a{r},{r} 0 0 1 {r},-{r}z'
def mark(x,y,s):return f'<path fill-rule="evenodd" fill="{O}" d="{rr(x,y,s,s,s*.36)} {rr(x+s*.25,y+s*.25,s*.5,s*.5,s*.11)}"/>'
QR=open(os.path.join(os.path.dirname(__file__),'..','qr.txt')).read().strip().split('|')
def qr(x,y,s,pad=.5):
    n=int(QR[1]);return f'<rect x="{x-pad}" y="{y-pad}" width="{s+2*pad}" height="{s+2*pad}" rx=".4" fill="#fff"/><g transform="translate({x},{y}) scale({s/n})" fill="#000">{QR[0]}</g>'
def svg(body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}in" height="{H}in" viewBox="0 0 {W} {H}">{body}</svg>'
cx=W/2
# ---- VERTICAL: frosted tall card, centred at eye level ----
fx,fw,fy,fh=2.5,W-5,12,33.4
b=[f'<path fill="{FROST}" d="{rr(fx,fy,fw,fh,1.4)}"/>']
ms=5.5;b.append(mark(cx-ms/2,fy+3,ms))
ws=size_for('inter','Pod Rentals',fw-4.5);y=fy+3+ms+2.2+ws*.73
b.append(text('inter','Workspace',ws,cx,y,'middle'));y+=ws*1.08;b.append(text('inter','Pod Rentals',ws,cx,y,'middle'))
y+=1.6;b.append(f'<rect x="{cx-3}" y="{y}" width="6" height=".35" fill="{O}"/>')
qs=9.5;y+=1.9;b.append(qr(cx-qs/2,y,qs))
y+=qs+.5+1.9;cs=size_for('arch','BOOK A POD',qs,.04);b.append(text('arch','BOOK A POD',cs,cx,y+cs*.72,'middle',.04))
open('glass_vertical.svg','w').write(svg(''.join(b)))
print('vertical card bottom',round(y+cs*.72+2,2),'card ends',fy+fh)
# ---- HORIZONTAL: frosted band across the panel at eye level ----
by,bh=24,12.5
b=[f'<rect x="0" y="{by}" width="{W}" height="{bh}" fill="{FROST}"/>',f'<rect x="0" y="{by+bh}" width="{W}" height=".35" fill="{O}"/>']
qs=6.2;qx=W-1.3-qs;qy=by+1.6;b.append(qr(qx,qy,qs,.35))
cs=size_for('arch','BOOK A POD',qs,.04);b.append(text('arch','BOOK A POD',cs,qx+qs/2,qy+qs+.35+1.05+cs*.72,'middle',.04))
ms=3.4;mx=1.2;my=by+bh/2-ms/2-.2;b.append(mark(mx,my,ms))
tx=mx+ms+.8;ws=size_for('inter','Pod Rentals',qx-.35-1.0-tx)
b.append(text('inter','Workspace',ws,tx,my+ms/2-.12));b.append(text('inter','Pod Rentals',ws,tx,my+ms/2+ws*.95))
open('glass_horizontal.svg','w').write(svg(''.join(b)))
