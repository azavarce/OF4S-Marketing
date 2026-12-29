import re
sp='<svg><use href="#itc-sp"/></svg>'
yt='<svg><use href="#itc-yt"/></svg>'
P='<span class="i-play"><svg><use href="#itc-pl"/></svg></span>'
def slot(f,w,h): return f"data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 width=%27{w}%27 height=%27{h}%27%3E%3Crect width=%27100%25%27 height=%27100%25%27 fill=%27%232d4a6e%27/%3E%3Ctext x=%2750%25%27 y=%2750%25%27 fill=%27white%27 font-family=%27Arial%27 font-size=%2736%27 text-anchor=%27middle%27%3EREPLACE WITH {f}%3C/text%3E%3C/svg%3E"
Y='https://i.ytimg.com/vi/%s/maxres%d.jpg'
def fr(v,n,x,y,w,h,alt): return f'<img class="i-f" src="{Y%(v,n)}" alt="{alt}" style="width:{1280/w*100:.1f}%;left:{-x/w*100:.1f}%;top:{-y/h*100:.1f}%"/>'
B='/blog/explore-our-projects-4/'
D=[('B0LiGQ6QGxs','South Florida Donor Network','How organ donation really works','Tyre Gray','Chief Administrative and Legal Officer','His own kidney transplant, and what it means to be an organ donor.',None,'If you get an opportunity to work with George and his team, do it.','designing-a-multi-department-workplace-for-south-florida-donor-network-18'),
('fYlYy-_qB2w','Martínez-Cid Law','Why talent comes before growth','Jordi Martínez-Cid','Managing Partner','Why he started his own firm, and why he puts talent before clients.','30axU5704OkONLzcoNyaAZ','Your service is excellent.','inside-martinez-cid-law-s-new-coral-gables-office-11'),
('_ASg32ZN5gM','EPGD Business Law','The costly mistake too many business owners make','Eric Gros-Dubois','Founding Partner','The legal mistakes he sees every day, and how he built his firm.','3zIhFnNn8JCPK3gNaGJms7','You guys were easy to work with.',None)]
pics=['<span class="i-h">'+fr(D[0][0],2,52,30,409,461,'Tyre Gray')+'</span><span class="i-h i-h2">'+fr(D[0][0],1,785,18,409,461,'George Dargham')+'</span>',fr(D[1][0],1,0,38,632,355,'Jordi Martínez-Cid during the episode'),fr(D[2][0],2,110,8,1000,562,'Eric Gros-Dubois during the episode')]
ep=te=''
for (v,c,h,n,r,t,s_,q,pr),pic,f in zip(D,pics,('tyre.jpg','jordi.jpg','eric.jpg')):
    btn=f'<a class="i-btn" href="https://open.spotify.com/episode/{s_}">{sp}Listen on Spotify</a>' if s_ else f'<a class="i-btn" href="https://www.youtube.com/watch?v={v}">{yt}Watch on YouTube</a>'
    ep+=f'''
        <article class="i-cd">
          <a class="i-vid" href="https://www.youtube.com/watch?v={v}" aria-label="Watch the full episode with {n}">{pic}{P}</a>
          <p class="i-cn">{c}</p>
          <h3>{h}</h3>
          <p class="i-wh"><b>{n}</b>{r}</p>
          <p class="i-su">{t}</p>
          <p class="i-ac">{btn}</p>
        </article>'''
    te+=f'''
        <article class="i-cd">
          <a class="i-clip{' i-r' if f=='eric.jpg' else ''}" aria-label="Watch what {n} says about working with OfficeFurniture4Sale"><img src="{slot(f,800,600)}" alt="{n}"/>{P}</a>
          <blockquote{' class="i-s"' if len(q)<34 else ''}>“{q}”</blockquote>
          <p class="i-wh"><b>{n}</b>{c}</p>
          <p class="i-ac">{f'<a class="i-lk" href="{B}{pr}">Check out the office project</a>' if pr else ''}</p>
        </article>'''
page=f'''<t t-name="website.of4s_in_the_chair">
  <t t-call="website.layout">
    <t t-set="additional_title">In the Chair with George Dargham</t>
    <div id="wrap" class="oe_structure of4s-v2 of4s-hm3">
      <t t-call="website.of4s_ds_v2_tokens"/>
      <t t-call="website.of4s_home_v3_css"/>
      <t t-call="website.of4s_in_the_chair_css"/>
      <t t-call="website.of4s_home_v3_chrome_header"/>
      <div id="itc">
      <section class="i-hero"><div class="i-wrap">
        <div class="i-txt">
          <h1>In the<br/> Chair <span>with George Dargham</span></h1>
          <p>George Dargham, CEO of OfficeFurniture4Sale, sits down with his clients, business leaders across South Florida, to talk about how they built their companies: the turning points, the mistakes and the lessons along the way.</p>
          <div class="i-row">
            <a class="i-btn i-white" href="#episodes">See the episodes</a>
            <div class="i-pair"><a class="i-btn" href="https://www.youtube.com/@Officefurniture4sale">{yt}Watch on YouTube</a><a class="i-btn" href="https://open.spotify.com/show/4whBlgldgSNeDPnkoMdxu6">{sp}Listen on Spotify</a></div>
          </div>
        </div>
        <div class="i-pic"><img src="{slot('george.jpg',1000,1335)}" alt="George Dargham, host of In the Chair"/></div>
      </div></section>
      <section class="i-g" id="episodes"><div class="i-wrap">
        <h2>Latest episodes</h2>
        <div class="i-g3">{ep}
        </div>
      </div></section>
      <section class="i-g i-why"><div class="i-wrap">
        <h2>Why they chose us</h2>
        <div class="i-g3">{te}
        </div>
      </div></section>
      <section class="i-cta"><div class="i-wrap">
        <div><h2>Let's plan your office</h2><p>Start with a free 3D plan of your space, or call us at (305) 889-3364.</p></div>
        <div class="i-row"><a class="i-btn" href="/request-a-free-quote">Get my free quote</a><a class="i-btn i-out" href="/blog/explore-our-projects-4">See our projects</a></div>
      </div></section>
      </div>
      <t t-call="website.of4s_in_the_chair_js"/>
      <t t-call="website.of4s_home_v3_footer"/>
    </div>
  </t>
</t>
'''
open('page.xml','w').write(re.sub(r'\n\s+','\n',page).strip().replace('"',"'"))
