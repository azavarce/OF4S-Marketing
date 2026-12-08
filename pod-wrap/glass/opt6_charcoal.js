// Six front-glass layouts, recreated from the reference mockups and fitted to the real glass (to scale).
const {chromium}=require('playwright');const fs=require('fs');
const DOOR=fs.readFileSync('door_outline.txt','utf8');const QR=fs.readFileSync('../qr.txt','utf8').trim().split('|');
const PW=23.03,DW=33.03,PH=83.86,DGW=31.6,DGH=83.39,F=1.6,M=1.2,TW=F+PW+M+DW+M+PW+F,TH=PH+2*F+1.2;
const D0=F+PW+M+(DW-DGW)/2,DY=F+(PH-DGH)/2,P3=F+PW+M+DW+M;
// visible glass (frame overlap from the drawing: .87 outer side, .59 mullion side, 1.38 top, 1.18 bottom)
const LX0=F+.87,LX1=F+PW-.59,RX0=P3+.59,RX1=P3+PW-.87,VT=F+1.38,VB=F+PH-1.18;
const LC=(LX0+LX1)/2,RC=(RX0+RX1)/2,DC=D0+(4.75+DGW-.95)/2,G=y=>F+y; // G: inches from top of glass -> pod y
const LIGHT=process.env.LIGHT==='1';const INK=LIGHT?'#1a1a1a':'#fff';
const O='#F26A1B',OL=LIGHT?'':'stroke="#111" stroke-width=".3" stroke-linejoin="round" paint-order="stroke"';
const rr=(x,y,w,h,r)=>`M${x+r},${y} h${w-2*r} a${r},${r} 0 0 1 ${r},${r} v${h-2*r} a${r},${r} 0 0 1 -${r},${r} h-${w-2*r} a${r},${r} 0 0 1 -${r},-${r} v-${h-2*r} a${r},${r} 0 0 1 ${r},-${r}z`;
const mark=(x,y,s,fill=O,ol=true)=>`<path fill-rule="evenodd" fill="${fill}" ${ol?OL:''} d="${rr(x,y,s,s,s*.36)} ${rr(x+s*.25,y+s*.25,s*.5,s*.5,s*.11)}"/>`;
const ring=(x,y,s,t,fill)=>`<path fill-rule="evenodd" fill="${fill}" d="${rr(x,y,s,s,s*.36)} ${rr(x+s*t,y+s*t,s*(1-2*t),s*(1-2*t),s*(.36-t))}"/>`;
const A=5.97; // "Pod Rentals" width per 1" of Inter Bold font size
const wm=(cx,top,w)=>{const s=w/A;return [`<text x="${cx}" font-family="Inter" font-weight="700" font-size="${s}" text-anchor="middle" fill="${INK}" ${OL}><tspan x="${cx}" y="${top+.73*s}">Workspace</tspan><tspan x="${cx}" y="${top+.73*s+1.15*s}">Pod Rentals</tspan></text>`,top+1.88*s];};
const qr=(cx,top,s)=>{const n=+QR[1],p=s*.06,q=s-2*p;return `<path fill="#fff" ${LIGHT?'stroke="#1a1a1a" stroke-width=".12"':OL} d="${rr(cx-s/2,top,s,s,s*.05)}"/><g transform="translate(${cx-s/2+p},${top+p}) scale(${q/n})" fill="#1a1a1a">${QR[0]}</g>`;};
const bap=(cx,base,w)=>`<text x="${cx}" y="${base}" font-family="Inter" font-weight="700" font-size="${w/6.9}" text-anchor="middle" textLength="${w}" lengthAdjust="spacingAndGlyphs" fill="${INK}" ${OL}>BOOK A POD</text>`;
const bar=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${O}" ${OL}/>`;
function rotName(cx,bottom,len){const s=len/A,band=1.83*s,x1=cx-band/2+.73*s;
 return `<g transform="translate(${x1},${bottom}) rotate(-90)"><text font-family="Inter" font-weight="700" font-size="${s}" fill="${INK}" ${OL}><tspan x="0" y="0">Workspace</tspan><tspan x="0" y="${1.15*s}">Pod Rentals</tspan></text></g>`;}
const clipL=`<clipPath id="cl"><rect x="${LX0}" y="${VT}" width="${LX1-LX0}" height="${VB-VT}"/></clipPath>`;
function pod(art){
 const g=[`<rect x="0" y="0" width="${TW}" height="${TH}" rx="3.5" fill="#1f1f21"/>`,
  `<rect x="${F}" y="${F}" width="${PW}" height="${PH}" fill="url(#gl)"/>`,`<rect x="${P3}" y="${F}" width="${PW}" height="${PH}" fill="url(#gl)"/>`,
  `<g transform="translate(${D0},${DY})"><path d="${DOOR}" fill="url(#gl)" stroke="#111" stroke-width=".25"/><rect x="2.2" y="30.9" width="1.9" height="22.3" rx=".9" fill="#9a6a3c"/></g>`,art];
 for(const [x0,l,r] of [[F,.87,.59],[P3,.59,.87]]) // frame lip over the glass edges
  g.push(`<g fill="#1f1f21"><rect x="${x0}" y="${F}" width="${l}" height="${PH}"/><rect x="${x0+PW-r}" y="${F}" width="${r}" height="${PH}"/><rect x="${x0}" y="${F}" width="${PW}" height="1.38"/><rect x="${x0}" y="${F+PH-1.18}" width="${PW}" height="1.18"/></g>`);
 return `<defs>${clipL}</defs>`+g.join('');}
// 1 · Vertical bold (pic 1, #1)
const c1=pod(bar(LX0+.9,G(10.6),.55,66.3)+mark(LC+1.3-5.2,G(17),10.4)+rotName(LC+1.3,G(64.2),34.1)
 +qr(RC,G(30.1),12.1)+bap(RC,G(30.1+12.1+4.2),13.4));
// 2 · Modern geometric, high (pic 1, #3): shape cut at the left frame, curved side 1" clear of the mullion; right column centred on the shape
function geo(top,s,cx,gTop){const x=LX1-3-s;const [w,wb]=wm(cx,gTop,17.5);
 return `<g clip-path="url(#cl)">${mark(x,top,s,O,false)}</g>`+w+qr(cx,wb+3.4,12.1)+bap(cx,wb+3.4+12.1+3.6,13.4);}
// 3 · Modern geometric: orange shape low on the left glass; right glass = QR, BOOK A POD, short orange line, name reading upward (name top level with the shape top)
const D3=G(42.2);
const c3=pod(`<g clip-path="url(#cl)">${mark(LX1-3-38,D3,38,O,false)}</g>`+rotName(RC,G(74.7),74.7-42.2)
 +bar(RC-6.5,D3-2.8,13,.45)+bap(RC,D3-2.8-3.4,12)+qr(RC,D3-2.8-3.4-1.6-2.2-12,12));
// 4 · Centered & clean (pic 2, #2): everything centred on the door, side lines level with the name
const [w4,w4b]=wm(DC,G(29.1),22);const ly=(G(29.1)+w4b)/2-.27;
const c4=pod(mark(DC-4.6,G(17.5),9.2)+w4+qr(DC,w4b+3.2,9.2)+bap(DC,w4b+3.2+9.2+3.4,12.2)
 +bar(LX0+1.7,ly,(LX1-2)-(LX0+1.7),.55)+bar(RX0+2,ly,(RX1-1.7)-(RX0+2),.55));
// 6 · Frosted logo shape (pic 2, #5): big tilted frosted shape cut at the left frame, kept 1" clear of the mullion, top and bottom
function frost(){const s=50,deg=10,cy=G(44.2);const pts=[];const r=s*.36;
 for(let a=0;a<360;a+=2){const t=a*Math.PI/180;for(const [ox,oy] of [[1,1],[-1,1],[-1,-1],[1,-1]]){} }
 // sample the rounded-square outline, rotate, measure the right-most point
 const sample=[];for(const [cx0,cy0,a0] of [[s/2-r,-s/2+r,-90],[s/2-r,s/2-r,0],[-s/2+r,s/2-r,90],[-s/2+r,-s/2+r,180]])for(let a=a0;a<=a0+90;a+=3){const t=a*Math.PI/180;sample.push([cx0+r*Math.cos(t),cy0+r*Math.sin(t)]);}
 const c=Math.cos(deg*Math.PI/180),sn=Math.sin(deg*Math.PI/180);const rot=sample.map(([x,y])=>[x*c-y*sn,x*sn+y*c]);
 const maxX=Math.max(...rot.map(p=>p[0])),minY=Math.min(...rot.map(p=>p[1])),maxY=Math.max(...rot.map(p=>p[1]));
 const cx=LX1-1-maxX;console.error('frost bbox y',(cy+minY-F).toFixed(1),(cy+maxY-F).toFixed(1));
 return `<g clip-path="url(#cl)"><g transform="translate(${cx},${cy}) rotate(${deg})">${ring(-s/2,-s/2,s,.25,(LIGHT?'rgba(120,135,150,.26)':'rgba(255,255,255,.42)'))}</g></g>`;}
// 2 · Frosted shape, everything centred on the door
const [w7,w7b]=wm(DC,G(22+9.4+2.2),19.5);
const c2=pod(frost()+mark(DC-4.7,G(22),9.4)+w7+qr(DC,w7b+3,10)+bap(DC,w7b+3+10+3.4,12.2));
// 5 · Split layout: logo + name reading upward on the left glass, orange base line; QR on the right glass, top level with the name
const n5t=G(32.9),n5b=G(65);
const c5=pod(mark(LC-5.1,G(18.2),10.2)+rotName(LC,n5b,n5b-n5t)+bar(LX0,G(74.5),LX1-LX0,.6)+qr(RC,n5t,11.8)+bap(RC,n5t+11.8+4,13.2));
// 6 · Frosted shape + vertical lockup on the right glass, spanning the height of the shape (QR top = shape top, logo bottom = shape bottom)
const ft=G(18.1),fb=G(70.3),w6=8.2,q6=11.2,lg6=fb-w6,nb6=lg6-2.4,nt6=ft+q6+3.3+3.4;
const c6=pod(frost()+qr(RC,ft,q6)+bap(RC,ft+q6+3.3,12.4)+rotName(RC,nb6,nb6-nt6)+mark(RC-w6/2,lg6,w6));
// 7 · Left glass only, horizontal (stacked): logo, name, QR, BOOK A POD
const XC=F+PW/2,[w8,w8b]=wm(XC,G(21+7.5+2.3),17.5);
const c7=pod(mark(XC-3.75,G(21),7.5)+w8+qr(XC,w8b+2.3,9.8)+bap(XC,w8b+2.3+9.8+1.4+1.0,9.8));
// 8 · Left glass only, vertical: QR on top, name reading upward, logo under
const ws8=36.5/(1.9+.55+A),ms8=1.9*ws8,nb8=G(73.9)-ms8-.55*ws8;
const c8=pod(qr(XC,G(22),9.8)+bap(XC,G(22+9.8+1.4+1.0),9.8)+rotName(XC,nb8,A*ws8)+mark(XC-ms8/2,G(73.9)-ms8,ms8));
const CH='#2a2a2a',W_=t=>t.replace('fill="'+INK+'"','fill="#fff"');
const c6c=pod(frost()+`<rect x="${RC-7.6}" y="${ft-2.2}" width="15.2" height="${fb-ft+4.4}" rx="1.2" fill="${CH}"/>`+qr(RC,ft,q6)+W_(bap(RC,ft+q6+3.3,12.4))+W_(rotName(RC,nb6,nb6-nt6))+mark(RC-w6/2,lg6,w6));
const T=[[c6,'Option 6 — as approved (clear glass)'],[c6c,'Option 6 — charcoal panel behind the graphics']];
const gl=`<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1">${LIGHT?'<stop offset="0" stop-color="#f4f4f2"/><stop offset=".6" stop-color="#e3e4e2"/><stop offset="1" stop-color="#d2d4d3"/>':'<stop offset="0" stop-color="#5d7488"/><stop offset=".55" stop-color="#3f5466"/><stop offset="1" stop-color="#33424f"/>'}</linearGradient>`;
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&display=block" rel="stylesheet"><style>
body{margin:0;font-family:Inter;background:#fff;color:#1a1a1a;width:1700px}.w{padding:50px 60px}h1{font-size:44px;margin:0 0 30px}
.g{display:grid;grid-template-columns:repeat(2,1fr);gap:40px 50px}.t svg{width:100%;display:block}.t b{display:block;font-size:28px;margin-top:10px;text-align:center}</style></head>
<body><div class="w"><h1>Option 6 — charcoal panel behind the right-glass graphics</h1><div class="g">${T.map(([c,t])=>`<div class="t"><svg viewBox="-2 -2 ${TW+4} ${TH+4}"><defs>${gl}</defs>${c}</svg><b>${t}</b></div>`).join('')}</div></div></body></html>`;
fs.writeFileSync('opt6c.html',html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:900},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/opt6c.html',{waitUntil:'networkidle'});await p.screenshot({path:process.argv[2],fullPage:true});await b.close();})();
