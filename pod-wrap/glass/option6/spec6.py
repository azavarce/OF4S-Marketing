# Builds the printer spec sheet (HTML) for option 6; render6_spec.js turns it into a letter-landscape PDF.
import re,json
W,H=23.03,83.86;VL_L,VL_R,VT,VB=1.74,1.46,1.88,1.88   # black frame + seal (to its inside edge), measured on the vendor drawing: outer side, middle side, top, bottom
S=json.load(open('spec.json'))
# art files are drawn on the clear-glass artboard; shift to panel-module coords for the drawings
S['left']['bbox']=[S['left']['bbox'][0]+VL_L,S['left']['bbox'][1]+VT,S['left']['bbox'][2]+VL_L,S['left']['bbox'][3]+VT]
for k in ('qr_top','bap_base','name_top','name_bottom','logo_top','logo_bottom'):S['right'][k]+=VT
S['right']['cx']+=VL_R
def inner(f):return re.sub(r'^<svg[^>]*>|</svg>$','',open(f).read())
def pane(art,x0,mull_left):
    # glass + frame lip + artwork, in inches, at x0
    l,r=(VL_R,VL_L) if mull_left else (VL_L,VL_R)
    return (f'<g transform="translate({x0},0)"><rect width="{W}" height="{H}" fill="#eef3f6"/><g transform="translate({l},{VT})">{art}</g>'
            f'<path fill="#222" d="M0,0h{W}v{VT}h-{W}z M0,{H-VB}h{W}v{VB}h-{W}z M0,0h{l}v{H}h-{l}z M{W-r},0h{r}v{H}h-{r}z"/></g>')
def dim(x1,y1,x2,y2,label,side=0,c='#d2261f'):
    tx,ty=(x1+x2)/2,(y1+y2)/2;vert=abs(x1-x2)<1e-6
    off=-.6 if side else .6
    t=(f'<text x="{tx+(off if vert else 0)}" y="{ty+(.35 if vert else -.5)}" font-size="1.25" fill="{c}" '
       f'text-anchor="{("end" if side else "start") if vert else "middle"}" font-family="Inter,Arial" font-weight="700">{label}</text>')
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width=".12" marker-start="url(#a)" marker-end="url(#a)"/>'+t)
DEFS='<defs><marker id="ar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="#d2261f"/></marker><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><circle cx="5" cy="5" r="3" fill="#d2261f"/></marker></defs>'
pts=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',open('left.svg').read().split(' d=')[1])]
YR=max(pts)[1]-3
def din(x1,y1,x2,y2,label,fs=1.3,c='#d2261f'):
    # dimension drawn INSIDE the clear glass, arrows touching the inside edge of the black frame
    vert=abs(x1-x2)<1e-6;tx,ty=(x1+x2)/2,(y1+y2)/2
    t=(f'<text transform="translate({tx+fs*.9},{ty}) rotate(-90)" font-size="{fs}" text-anchor="middle" fill="{c}" font-family="Inter,Arial" font-weight="800">{label}</text>' if vert else
       f'<text x="{tx}" y="{ty+fs*1.2}" font-size="{fs}" text-anchor="middle" fill="{c}" font-family="Inter,Arial" font-weight="800">{label}</text>')
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{fs*.11}" marker-start="url(#ar)" marker-end="url(#ar)"/>'+t
L,R=inner('left.svg'),inner('right.svg')
# ---- page 1: pod front elevation ----
DGW=33.03;M=1.6
elev=(f'<svg viewBox="-3 -6 {W*2+DGW+2*M+6} {H+12}" style="height:5.15in">{DEFS}'+pane(L,0,False)
      +f'<rect x="{W}" y="0" width="{M}" height="{H}" fill="#222"/><g transform="translate({W+M},0)"><rect width="{DGW}" height="{H}" fill="#eef3f6" stroke="#222" stroke-width="1"/>'
      f'<text x="{DGW/2}" y="{H/2}" font-size="2.4" text-anchor="middle" fill="#7a8894" font-family="Inter,Arial" font-weight="700">DOOR</text>'
      f'<text x="{DGW/2}" y="{H/2+3.2}" font-size="2" text-anchor="middle" fill="#7a8894" font-family="Inter,Arial">leave clear</text></g>'
      f'<rect x="{W+M+DGW}" y="0" width="{M}" height="{H}" fill="#222"/>'+pane(R,W+2*M+DGW,True)
      +''.join(f'<text x="{x}" y="-2" font-size="2.6" text-anchor="middle" font-family="Inter,Arial" font-weight="800" fill="#1a1a1a">{t}</text>'
               for x,t in ((W/2,'A · LEFT GLASS'),(W+M+DGW/2,'DOOR'),(W*1.5+2*M+DGW,'B · RIGHT GLASS')))+din(VL_L,VT+3,W-VL_R,VT+3,f'{W-VL_L-VL_R:.2f}"',2.1)+din(W-VL_R-3.2,VT,W-VL_R-3.2,H-VB,f'{H-VT-VB:.2f}"',2.1)+f'<g transform="translate({W+2*M+DGW},0)">'+din(VL_R,VT+3,W-VL_L,VT+3,f'{W-VL_L-VL_R:.2f}"',2.1)+din(W-VL_L-3.2,VT,W-VL_L-3.2,H-VB,f'{H-VT-VB:.2f}"',2.1)+'</g>'+'</svg>')
# ---- page 2: dimensioned panes ----
s=S['right'];fl=S['left']['bbox']
dl=(f'<svg viewBox="-9 -4 {W+20} {H+8}" style="height:6.6in">{DEFS}'+pane(L,0,False)+din(VL_L,VT+2.2,W-VL_R,VT+2.2,f'{W-VL_L-VL_R:.2f}" clear width')+din(VL_L+.7,VT,VL_L+.7,H-VB,f'{H-VT-VB:.2f}" clear height')
    +dim(-3,VT,-3,fl[1],f'{fl[1]-VT:.2f}"',1)+dim(-3,fl[1],-3,fl[3],f'{fl[3]-fl[1]:.2f}"',1)+dim(-3,fl[3],-3,H-VB,f'{H-VB-fl[3]:.2f}"',1)
    +dim(fl[2],YR,W-VL_R,YR,'1.00"')
    +f'<text x="{W/2}" y="{H+3}" font-size="1.3" text-anchor="middle" font-family="Inter,Arial" fill="#444">Dimensions from inside edge of the black frame</text></svg>')
cx=s['cx']
dr=(f'<svg viewBox="-4 -4 {W+20} {H+8}" style="height:6.6in">{DEFS}'+pane(R,0,True)+din(VL_R,VT+2.2,W-VL_L,VT+2.2,f'{W-VL_L-VL_R:.2f}" clear width')+din(W-VL_L-2.6,VT,W-VL_L-2.6,H-VB,f'{H-VT-VB:.2f}" clear height')
    +dim(W+3,VT,W+3,s['qr_top'],f'{s["qr_top"]-VT:.2f}"')+dim(W+3,s['qr_top'],W+3,s['qr_top']+s['qr'],'11.20" QR')
    +dim(W+3,s['qr_top']+s['qr'],W+3,s['name_top'],f'{s["name_top"]-s["qr_top"]-s["qr"]:.2f}"')
    +dim(W+3,s['name_top'],W+3,s['name_bottom'],f'{s["name_len"]:.2f}" name')
    +dim(W+3,s['name_bottom'],W+3,s['logo_top'],f'{s["logo_top"]-s["name_bottom"]:.2f}"')
    +dim(W+3,s['logo_top'],W+3,s['logo_bottom'],'8.20" logo')+dim(W+3,s['logo_bottom'],W+3,H-VB,f'{H-VB-s["logo_bottom"]:.2f}"')
    +dim(cx-s['qr']/2,s['qr_top']-1.6,cx+s['qr']/2,s['qr_top']-1.6,'11.20"')
    +dim(VL_R,s['logo_bottom']+2,cx-s['logo']/2,s['logo_bottom']+2,f'{cx-s["logo"]/2-VL_R:.2f}"')
    +dim(cx+s['logo']/2,s['logo_bottom']+2,W-VL_L,s['logo_bottom']+2,f'{W-VL_L-cx-s["logo"]/2:.2f}"')
    +f'<text x="{W/2}" y="{H+3}" font-size="1.3" text-anchor="middle" font-family="Inter,Arial" fill="#444">All elements centred between the frame edges</text></svg>')
vis_w,vis_h=W-VL_L-VL_R,H-VT-VB
CSS='''@page{size:11in 8.5in;margin:.45in}body{font-family:Inter,Arial,sans-serif;color:#1a1a1a;font-size:9.5pt;margin:0}
h1{font-size:18pt;margin:0}h2{font-size:11pt;margin:.14in 0 .05in;text-transform:uppercase;letter-spacing:.06em}.sub{color:#555;margin:.03in 0 .12in}
.row{display:flex;gap:.3in;align-items:flex-start}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:3px 6px;text-align:left;vertical-align:top}
th{background:#f1f1f1}.page{page-break-after:always}.sw{display:inline-block;width:10px;height:10px;border:1px solid #999;vertical-align:middle;margin-right:4px}
ul{margin:.03in 0;padding-left:.18in}li{margin:1px 0}.note{background:#fff4ec;border-left:3px solid #F26A1B;padding:5px 8px;margin-top:.1in}'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="page"><h1>Workspace Pod Rentals — front glass graphics (Option 6)</h1>
<div class="sub">Production spec for the printer · 1 pod · 2 glass panes · door stays clear · Dec 2026</div>
<div class="row"><div>{elev}</div><div style="flex:1">
<h2>Files supplied</h2><table><tr><th></th><th>File</th><th>Artboard</th></tr>
<tr><td>A</td><td>pod-glass_OPTION6_LEFT-glass_frosted-vinyl-cut_19.83x80.10in_PRINT.pdf</td><td>19.83 × 80.10 in, 1:1</td></tr>
<tr><td>B</td><td>pod-glass_OPTION6_RIGHT-glass_printed-graphics_19.83x80.10in_PRINT.pdf</td><td>19.83 × 80.10 in, 1:1</td></tr></table>
<p style="margin:.05in 0">Vector PDFs at full size, with text converted to outlines (no fonts needed) and a transparent background. Each artboard is the <b>clear glass inside the black frame</b> (not the full panel), so the artboard edges are the frame edges.</p>
<h2>A · Left glass: frosted shape</h2><ul>
<li><b>Material:</b> frosted / etched-glass vinyl, contour-cut (no print). The grey in the file only marks the cut shape.</li>
<li>One piece, about <b>{S["left"]["w"]:.2f} × {S["left"]["h"]:.2f} in</b>, a rounded-square ring tilted 10°.</li>
<li>The straight left side is the cut edge. It sits <b>flush against the black left frame</b>. Fit or trim it on site so there's no gap.</li>
<li>The curved right side sits <b>1.00 in clear</b> of the middle frame. The shape does not touch the top or bottom frame.</li></ul>
<h2>B · Right glass: printed graphics</h2><ul>
<li><b>Material:</b> printed vinyl, contour-cut to the elements, no background (clear glass between them).</li>
<li><span class="sw" style="background:#fff"></span>QR tile: <b>opaque white</b>, 11.20 in square, with a <b>0.12 in black outline</b> (#1A1A1A) centred on its edge (11.32 in outside). Do not scale it down or change it. It links to workspacepodrentals.com.</li>
<li><span class="sw" style="background:#1a1a1a"></span>Text "BOOK A POD" and "Workspace / Pod Rentals": black #1A1A1A, reads bottom to top.</li>
<li><span class="sw" style="background:#F26A1B"></span>Logo: orange #F26A1B (about Pantone 1585 C). Print it <b>over a white underbase</b> so it stays bright on glass.</li></ul>
<h2>Both panes</h2><ul><li>Apply to the <b>outside</b> face of the glass, in the visible area inside the black frame.</li>
<li>Outdoor / UV-rated, removable adhesive preferred (event rental unit).</li></ul>
</div></div></div>
<div><h1 style="font-size:14pt">Placement</h1><div class="sub">Clear glass between the black frames: <b>{W-VL_L-VL_R:.2f} in wide × {H-VT-VB:.2f} in high</b> (each pane). All dimensions in inches, measured from the inside edge of the black frame.</div>
<div class="row"><div style="text-align:center"><b>A · LEFT GLASS</b><br>{dl}</div><div style="text-align:center"><b>B · RIGHT GLASS</b><br>{dr}</div>
<div style="flex:1"><h2>Glass and frame</h2><table>
<tr><td>Side panel incl. frame (drawing)</td><td>{W} × {H}</td></tr><tr><td><b>Clear glass inside the black frame</b></td><td>≈ {vis_w:.2f} × {vis_h:.2f}</td></tr>
<tr><td>Black frame + seal</td><td>outer side 1.74 · middle side 1.46 · top 1.88 · bottom 1.88</td></tr>
<tr><td>Glass starts above floor</td><td>≈ 4</td></tr></table>
<p>The panel size comes from the manufacturer drawing. The black frame widths were measured from that drawing (about ±0.15 in), so they need checking on site.</p>
<div class="note"><b>Please verify on site before cutting:</b> measure the clear glass inside the black frame on both panes. If it differs, keep each element's size and these spacings, centre the graphics on pane B, and keep the frosted shape 1.00 in from the middle frame.</div>
<h2>Please send before production</h2><ul><li>A digital proof with sizes, and an orange colour proof if possible.</li><li>Your recommended films (frosted, printed with white ink, laminate).</li><li>Price, turnaround, and whether you install.</li></ul>
</div></div></div></body></html>'''
open('spec.html','w').write(html)
