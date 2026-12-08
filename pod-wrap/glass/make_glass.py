# Glass-panel decal for the 6-person pod (side glass panel 23.03" x 83.86").
# Usage: python3 make_glass.py <fonts_dir>   -> writes glass_vertical.svg / glass_horizontal.svg (inches)
import sys,os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FD=sys.argv[1]
BLACK=os.environ.get('BLACK')=='1'   # BLACK=1 -> black text, no outline
CARD=os.environ.get('CARD')=='1'     # CARD=1 -> white text on a charcoal background (vertical layout)
OL='' if (BLACK or CARD) else ' stroke="#111111" stroke-width=".32" stroke-linejoin="round" paint-order="stroke"'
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
    return f'<path fill="{fill}"{OL} d="{" ".join(out)}"/>'
def size_for(font,t,width,track=0):return width/tw(font,t,1,track)
def rr(x,y,w,h,r):return f'M{x+r},{y} h{w-2*r} a{r},{r} 0 0 1 {r},{r} v{h-2*r} a{r},{r} 0 0 1 -{r},{r} h-{w-2*r} a{r},{r} 0 0 1 -{r},-{r} v-{h-2*r} a{r},{r} 0 0 1 {r},-{r}z'
def mark(x,y,s):return f'<path fill-rule="evenodd" fill="{O}"{OL} d="{rr(x,y,s,s,s*.36)} {rr(x+s*.25,y+s*.25,s*.5,s*.5,s*.11)}"/>'
QR=open(os.path.join(os.path.dirname(__file__),'..','qr.txt')).read().strip().split('|')
def qr(x,y,s,pad=.5):
    n=int(QR[1]);return f'<rect x="{x-pad}" y="{y-pad}" width="{s+2*pad}" height="{s+2*pad}" rx=".4" fill="#fff"/><g transform="translate({x},{y}) scale({s/n})" fill="#000">{QR[0]}</g>'
def svg(body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}in" height="{H}in" viewBox="0 0 {W} {H}">{body}</svg>'
WHITE='#1a1a1a' if BLACK else '#ffffff'
# Door glass, traced from the vendor drawing (inches, origin = top-left of the door glass).
DW,DH=31.6,83.39          # 26.85" (handle recess -> right edge) + 4.75" recess depth; 83.39" tall
CUT=4.75                  # depth of the handle recess on the left edge
HINGES=[(9.4,15.8),(25.2,30.6),(53.2,58.6),(69.1,74.5)]
HN=.95                    # hinge notch depth on the right edge
def door_outline():
    r=1.0;p=f'M{r},0 H{DW-r} A{r},{r} 0 0 1 {DW},{r}'
    for a,b in HINGES:p+=f' V{a} C{DW},{a+.9} {DW-HN},{a} {DW-HN},{a+.9} V{b-.9} C{DW-HN},{b} {DW},{b-.9} {DW},{b}'
    p+=f' V{DH-r} A{r},{r} 0 0 1 {DW-r},{DH} H{r} A{r},{r} 0 0 1 0,{DH-r}'
    p+=f' V59.4 C0,56.4 {CUT},57.3 {CUT},54.3 V30.6 C{CUT},27.6 0,28.5 0,24.1 V{r} A{r},{r} 0 0 1 {r},0 Z'
    return p
def qr_tile(x,y,s,pad=.6):
    n=int(QR[1]);return f'<path fill="#ffffff"{OL if not BLACK else ' stroke="#1a1a1a" stroke-width=".12"'} d="{rr(x-pad,y-pad,s+2*pad,s+2*pad,.7)}"/><g transform="translate({x},{y}) scale({s/n})" fill="#1a1a1a">{QR[0]}</g>'
def stack(cx,top,ms=7.5,tw_=17.5,qs=8.6):
    """Logo / wordmark / QR / CTA, sized + spaced like reference option 1."""
    b=[mark(cx-ms/2,top,ms)];ws=size_for('inter','Pod Rentals',tw_)
    G=2.3;y=top+ms+G+ws*.73;b.append(text('inter','Workspace',ws,cx,y,'middle',fill=WHITE))
    y+=ws*1.1;b.append(text('inter','Pod Rentals',ws,cx,y,'middle',fill=WHITE))
    y+=G+.6;b.append(qr_tile(cx-qs/2,y,qs));y+=qs+.6+1.4
    cs=size_for('arch','BOOK A POD',qs+1.2,.04);b.append(text('arch','BOOK A POD',cs,cx,y+cs*.72,'middle',.04,fill=WHITE))
    return ''.join(b),y+cs*.72
def svg_sz(w,h,body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}in" height="{h}in" viewBox="0 0 {w} {h}">{body}</svg>'
TOP=21  # top of logo, inches below top of glass (centres the group ~ handle height)
# A) side glass, stacked
body,bot=stack(W/2,TOP);open('glass_panel.svg','w').write(svg(body));print('panel',TOP,round(bot,2))
# B) door: centred in the clear area between the handle recess and the hinges
dcx=(CUT+DW-HN)/2;body,bot=stack(dcx,TOP);open('glass_door.svg','w').write(svg_sz(DW,DH,body));print('door x',round(dcx,2),round(bot,2))
open('door_outline.txt','w').write(door_outline())
# C) side glass: QR on top (upright), then the logo + two-line wordmark as one lockup rotated 90deg
#    (logo at the bottom, "Workspace" / "Pod Rentals" read upward on two lines)
b=[f'<rect x="2.8" y="18.8" width="{W-5.6}" height="58.4" rx="1.2" fill="#2a2a2a"/>'] if CARD else [];cx=W/2;qs=8.6;qtop=22
b.append(qr_tile(cx-qs/2,qtop+.6,qs));cs=size_for('arch','BOOK A POD',qs+1.2,.04)
cy=qtop+qs+1.2+1.4+cs*.72;b.append(text('arch','BOOK A POD',cs,cx,cy,'middle',.04,fill=WHITE))
y0=cy+3.2;y1=73.9                      # lockup runs from y1 (bottom) up to y0
a=tw('inter','Pod Rentals',1);ws=min((y1-y0)/(1.9+.55+a),15.5/1.83)
ms=1.9*ws;gap=.55*ws;band=1.83*ws    # band = cap-top of line 1 -> baseline of line 2
L=ms+gap+a*ws;ybot=(y0+y1)/2+L/2     # centre the lockup in its space
x1=cx-band/2+.73*ws                  # baseline x of line 1 ("Workspace")
b.append(f'<g transform="translate({x1},{ybot-ms-gap}) rotate(-90)">{text("inter","Workspace",ws,0,0,fill=WHITE)}{text("inter","Pod Rentals",ws,0,ws*1.1,fill=WHITE)}</g>')
b.append(mark(cx-ms/2,ybot-ms,ms))
open('glass_rotated.svg','w').write(svg(''.join(b)));print('rotated ws',round(ws,2),'lockup',round(ybot-L,2),'->',round(ybot,2),'band',round(band,2))
