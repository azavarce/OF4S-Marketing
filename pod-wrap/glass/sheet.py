# One-page options sheet (layout A/B x colour) built from the mockup PNGs. Usage: python3 sheet.py out.html
import sys,base64,io
from PIL import Image
TW=1.6+23.03+1.2+33.03+1.2+23.03+1.6;W=3*TW+28+8;sc=2400/W
src={'dark':'pod-glass-options-mockup.png','light':'pod-glass-options-mockup_light-background.png',
     'black':'pod-glass-options-mockup_BLACK-TEXT_light-background.png','card':'pod-glass-options-mockup_CHARCOAL-BG_light-background.png'}
cells={}
for k,f in src.items():
    im=Image.open(f)
    for o,i in {'h':0,'v':2}.items():
        x=(i*(TW+14)+4)*sc;c=im.crop((round(x-6),int(6*sc-6),round(x+TW*sc+6),int((6+86.66+3.2)*sc+6)))
        b=io.BytesIO();c.save(b,'PNG');cells[o+k]='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
cols=[('dark','White','seen against the dark inside'),('light','White','seen against a light background'),
      ('black','Black','seen against a light background'),('card','Charcoal background','white text, same look on any background')]
rows=[('h','A','Horizontal','Logo, name and QR stacked'),('v','B','Vertical','Name turned sideways, QR on top')]
th=''.join(f'<div class="ch"><b>{c}</b><span>{d}</span></div>' for _,c,d in cols)
body=''
for o,L,n,d in rows:
    body+=f'<div class="rh"><div class="big">{L}</div><b>{n}</b><span>{d}</span></div>'
    for k,c,_ in cols:
        body+=(f'<div class="cell na">Vertical only</div>' if (o=='h' and k=='card') else
               f'<div class="cell"><img src="{cells[o+k]}"><div class="tag">{L} · {c.split()[0]}</div></div>')
html=f'''<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=block" rel="stylesheet"><style>
body{{margin:0;background:#fff;font-family:Inter;color:#1a1a1a;width:2700px}}
.wrap{{padding:60px 70px 50px}}
h1{{font-size:46px;margin:0 0 6px;font-weight:800}} .sub{{font-size:26px;color:#555;margin-bottom:36px}} .sub b{{color:#F26A1B}}
.g{{display:grid;grid-template-columns:300px repeat(4,1fr);gap:26px 36px;align-items:center}}
.ch{{text-align:center;padding-bottom:6px;border-bottom:3px solid #eee}} .ch b{{display:block;font-size:30px}} .ch span{{font-size:20px;color:#777}}
.rh b{{display:block;font-size:30px}} .rh span{{font-size:20px;color:#777}}
.big{{width:64px;height:64px;border-radius:16px;background:#F26A1B;color:#fff;font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center;margin-bottom:12px}}
.cell img{{width:100%;display:block}} .tag{{text-align:center;font-weight:600;font-size:22px;margin-top:10px}}
.na{{height:100%;min-height:300px;border:3px dashed #e5e5e5;border-radius:18px;display:flex;align-items:center;justify-content:center;color:#aaa;font-size:22px}}
.note{{margin-top:34px;font-size:21px;color:#666;line-height:1.5}}
</style></head><body><div class="wrap">
<h1>Workspace Pod Rentals — front glass options</h1>
<div class="sub">Pick a <b>layout</b> (A or B) and a <b>style</b> (White, Black or Charcoal), e.g. “B · White”. It goes on the left glass panel; the rest of the glass stays clear.</div>
<div class="g"><div></div>{th}{body}</div>
<div class="note">White has a thin black outline so it stays readable on dark or light. Black reads best when the background behind the glass is light.
Charcoal is a solid dark panel (the pod's own color), so it looks the same whatever is behind the glass, but it's not see-through.<br>
The QR code always sits on a small white square so phones can scan it.</div>
</div></body></html>'''
open(sys.argv[1],'w').write(html)
