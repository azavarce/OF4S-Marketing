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
WHITE='#ffffff'
def qr_tile(x,y,s,style,pad=.9):
    n=int(QR[1]);g=f'<g transform="translate({x},{y}) scale({s/n})" fill="{{}}">{QR[0]}</g>'
    if style=='orange':return f'<path fill="{O}" d="{rr(x-pad,y-pad,s+2*pad,s+2*pad,.9)}"/>'+g.format('#1a1a1a')
    if style=='frost':return f'<path fill="{FROST}" d="{rr(x-pad,y-pad,s+2*pad,s+2*pad,.9)}"/>'+g.format('#1a1a1a')
    # inverted: white modules straight on clear glass (QR modules draw dark squares -> draw white quiet-zone-less)
    return g.format(WHITE)
# ---- VERTICAL, no background: graphics straight on the glass ----
def vertical(style,top=14):
    b=[];ms=5.5;b.append(mark(cx-ms/2,top,ms))
    ws=size_for('inter','Pod Rentals',W-7);y=top+ms+2.2+ws*.73
    b.append(text('inter','Workspace',ws,cx,y,'middle',fill=WHITE));y+=ws*1.08;b.append(text('inter','Pod Rentals',ws,cx,y,'middle',fill=WHITE))
    y+=1.6;b.append(f'<rect x="{cx-3}" y="{y}" width="6" height=".35" fill="{O}"/>')
    qs=9.5;y+=2.4;b.append(qr_tile(cx-qs/2,y,qs,style))
    y+=qs+.9+1.9;cs=size_for('arch','BOOK A POD',qs+1.8,.04);b.append(text('arch','BOOK A POD',cs,cx,y+cs*.72,'middle',.04,fill=WHITE))
    print(style,'bottom',round(y+cs*.72,2))
    open(f'glass_{style}.svg','w').write(svg(''.join(b)))
for s in ('orange','frost'):vertical(s)
