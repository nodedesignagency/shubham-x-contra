"""Builds the five-slide deck (../index.html) as live text plus plain SVG shapes. Run: python3 deck.py"""
import base64, math, os, random
from cards import scene, VARS
HERE=os.path.dirname(os.path.abspath(__file__))
INK,BONE='#151a18','#efeee6'
YEL=('#ffe02e','#d6b300'); ORG=('#ff5b22','#c73d0a')
LIL=('#b99bff','#9676e6','#d3c0ff','#7b5bcb'); WHT=('#efeee6','#cfcdc2','#f8f7f1','#b3b1a6'); GRN=('#58b947','#3f9330','#86d477','#2f7523')
CODERS=(LIL,WHT,GRN)
U,V=(.80,.36),(.74,-.42)
f=lambda v:f'{v:.1f}'
S=lambda ps:' '.join(f'{f(x)},{f(y)}' for x,y in ps)
def poly(ps,fill,sw=1.5,st=INK): return f'<polygon points="{S(ps)}" fill="{fill}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"/>'
class Iso:
    """Isometric card space: u runs down-right, v runs up-right, z runs straight down."""
    def __init__(s,x,y,cu,cv): s.x,s.y,s.cu,s.cv=x,y,cu,cv
    def __call__(s,u,v,z=0): return (s.x+u*s.cu*U[0]+v*s.cv*V[0], s.y+u*s.cu*U[1]+v*s.cv*V[1]+z)
def card(P,z,box,cut,th,cols,layers=1,lay=INK,sw=1.5):
    """A punched card with a clipped front corner. box=(u0,u1,v0,v1), cut=(du,dv)."""
    a,b,c,d=box; ku,kv=cut; e=[(a,c),(b-ku,c),(b,c+kv),(b,d)]; g=[]
    for (p,q),col in zip(zip(e,e[1:]),(cols[1],cols[2],cols[3])):
        g.append(poly([P(*p,z),P(*q,z),P(*q,z+th),P(*p,z+th)],col,sw))
    for i in range(1,layers): g.append(f'<polyline points="{S([P(*p,z+th*i/layers) for p in e])}" fill="none" stroke="{lay}" stroke-width="1"/>')
    g.append(poly([P(*p,z) for p in e]+[P(a,d,z)],cols[0],sw)); return g
def slot(P,u,v,z,hu,hv,fill,sw=1.4): 
    hu/=P.cu; hv/=P.cv
    return poly([P(u-hu,v-hv,z),P(u+hu,v-hv,z),P(u+hu,v+hv,z),P(u-hu,v+hv,z)],fill,sw)
def ray(P,u,v,z0,z1,ru,rv,cols,sw=1.2):
    ru/=P.cu; rv/=P.cv; A,B,D=(u-ru,v-rv),(u+ru,v-rv),(u+ru,v+rv)
    return [poly([P(*A,z0),P(*B,z0),P(*B,z1),P(*A,z1)],cols[0],sw),poly([P(*B,z0),P(*D,z0),P(*D,z1),P(*B,z1)],cols[1],sw)]
def flat(P,u,v,z,size,t,weight=480):
    x,y=P(u,v,z); return f'<text transform="matrix({U[0]} {U[1]} {-V[0]} {-V[1]} {f(x)} {f(y)})" font-size="{size}" font-weight="{weight}" letter-spacing="{-.045*size:.1f}" fill="{INK}">{t}</text>'
light=lambda g,delay=0:f'<g class="light" style="--d:{delay}s">'+'\n'.join(g)+'</g>'

# 2 ---- 46 x 24 slots minus the 28 in the clipped corner = 1,076, one per item
def score():
    P=Iso(539,690,22.4,29.3); N,M,k=46,24,7; g=[]
    g+=card(P,0,(-1.1,N-1+1.1,-.9,M-1+.9),(k-.5+1.1,k-.5+.9),30,(INK,'#2a322e','#4a544f','#0c0f0e'),5,'#59645e')
    cells=[(u,v) for u in range(N) for v in range(M-1,-1,-1) if (N-1-u)+v>=k]
    assert len(cells)==1076
    for i,(u,v) in enumerate(cells): g.append(slot(P,u,v,0,5,10.2,YEL[0] if i<783 else BONE if i<939 else ORG[0],0))
    return '\n'.join(g)

# 3 ---- one card per contradictory row: 1, 37 and 1
def screening():
    cu,cv,th=35,60,13; box=(-2.35,10.75,-.62,2.62); shift=(box[1]-box[0])*cu+72; rnd=random.Random(7); g=[]
    for k,n in enumerate((1,37,1)):
        bx,by=604+k*shift*U[0],514+k*shift*U[1]; top=by-(n-1)*th; layer=[]
        for i in range(n):
            j=0 if i in (0,n-1) else rnd.uniform(-5,5)
            P=Iso(bx+j,by-i*th,cu,cv); layer+=card(P,0,box,(1.1,.64),th,CODERS[k],1,sw=1.4)
        P=Iso(bx,top,cu,cv)
        filled={(2,0),(5,0),(3,1),(8,1),(1,2),(6,2)}
        for v in range(3):
            for u in range(11):
                if (u,v)==(0,0): layer.append(slot(P,u,v,0,7,19,ORG[0]))
                elif (u,v) in filled: layer.append(slot(P,u,v,0,7,19,YEL[0]))
                else: layer.append(slot(P,u,v,0,7,19,'none',1.1))
        layer.append(flat(P,box[0]+.32,-.36,0,44,f'C{k+1}'))
        g.append('<g>'+'\n'.join(layer)+'</g>')
    return '\n'.join(g)

# 4 ---- a table whose top row is drawn: beams through all three cards = alpha, out of ten
CODES=[('207',.403,53,'Rare, so every split counts for more','Add five borderline examples'),
 ('3',.486,164,'Broad, so it becomes a catch-all','Tighten what is in and what is out'),
 ('210',.616,41,'Overlaps with code 209','Agree one rule for 209 or 210'),
 ('209',.667,39,'Unclear when it is a second tag','Define main and second tags'),
 ('19',.977,157,'Clear wording, easy to spot','Use it as our model')]
CX=lambda i:312+i*312
def codes():
    g=[]; N,M=5,2; cols=(LIL,('#ffffff','#d9d7cc','#ffffff','#bdbbb0'),GRN)
    order=[(2,0),(4,1),(0,1),(3,0),(1,1),(1,0)]
    for i,(_,a,*_r) in enumerate(CODES):
        P=Iso(CX(i)+62,284,36,54); box=(-.8,N-1+.8,-.68,M-1+.68); gap=88
        stops={c:n%3 for n,c in enumerate(order[:10-round(a*10)])}
        cells=sorted(((u,v) for u in range(N) for v in range(M)),key=lambda q:(-q[1],q[0]))
        def rays(k):
            r=[]
            for u,v in cells:
                s=stops.get((u,v),9)
                if s>=k: r+=ray(P,u,v,(k-1)*gap,k*gap if k<3 else 2*gap+92,3,6.5,YEL if s==9 else ORG,1.1)
            return light(r,.15*k)
        g.append(rays(3))
        for k in (2,1,0):
            c=card(P,k*gap,box,(.85,.57),13,cols[k],2)
            for u,v in cells:
                s=stops.get((u,v),9); c.append(slot(P,u,v,k*gap,7,18,ORG[0] if s==k else INK if s<k else YEL[0],1.2))
            g.append('\n'.join(c))
            if k: g.append(rays(k))
    for y in (738,802,914): g.append(f'<line x1="90" y1="{y}" x2="1830" y2="{y}" stroke="{INK}" stroke-width="1.5"/>')
    return '\n'.join(g)

# 5 ---- one slot per day; light drops through on the four milestone days
STEP,SX,SY,SL=50,112,728,.2
MILE={5:'Calibration session',14:'Gold-standard set',21:'Re-code 50 items',30:'Final review'}
day=lambda d,q=.5:(SX+STEP*(d-.5)+60*q, SY-SL*STEP*(d-.5)+52*q)
def plan():
    g=[]; T=lambda t,q,z=0:(SX+STEP*t+60*q,SY-SL*STEP*t+52*q+z)
    floor=852
    beams=[]
    for d in MILE:
        x,y=day(d); beams+=[poly([(x-13,y),(x+3,y),(x+3,floor),(x-13,floor)],YEL[0],1.3),poly([(x+3,y),(x+15,y-3),(x+15,floor-3),(x+3,floor)],YEL[1],1.3)]
    g.append(light(beams,.2))
    a,b,th=-.55,30.55,24; cut=1.5
    g.append(poly([T(a,0),T(a,1),T(a,1,th),T(a,0,th)],WHT[3])); g.append(poly([T(a,1),T(b-cut,1),T(b-cut,1,th),T(a,1,th)],WHT[1])); g.append(poly([T(b-cut,1),T(b,.45),T(b,.45,th),T(b-cut,1,th)],WHT[2]))
    for i in range(1,4): g.append(f'<polyline points="{S([T(a,0,th*i/4),T(a,1,th*i/4),T(b-cut,1,th*i/4),T(b,.45,th*i/4)])}" fill="none" stroke="{INK}" stroke-width="1"/>')
    g.append(poly([T(a,0),T(b,0),T(b,.45),T(b-cut,1),T(a,1)],BONE))
    for d in range(1,31):
        t=d-.5; m=d in MILE; w=.2 if m else .1; q0,q1=(.18,.82) if m else (.28,.72)
        if d==30: q0,q1=.1,.62
        g.append(poly([T(t-w,q0),T(t+w,q0),T(t+w,q1),T(t-w,q1)],YEL[0] if m else INK,1.4))
    g.append(f'<line x1="90" y1="{floor}" x2="1830" y2="{floor}" stroke="{INK}" stroke-width="1.5"/>')
    return '\n'.join(g)

def T(cls,x,y,w,html,style=''): return f'<div class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;{style}">{html}</div>'
def slides():
    title,_=scene(VARS['a'])
    title=title.replace('<g id="light-1">','<g class="light" style="--d:.35s">').replace('<g id="light-2">','<g class="light" style="--d:.85s">').replace('<g id="light-3">','<g class="light" style="--d:1.35s">')
    yield 'title',INK,'#f2f1eb',title,'Three stacked punched cards, one per coder. Yellow light passes where all three match and orange light stops where one differs.',\
      '<h1 style="left:90px;top:80px">Where our<br>coding lines up<br><span class="q">and where it<br>doesn’t yet</span></h1>'+T('p',94,872,480,'One card per coder. Light reaches the bottom only where all three match: 72.8% of items.')
    yield 'score',YEL[0],INK,score(),'A punched card with 1,076 slots, one per item: 783 matched exactly, 156 partly matched and 137 to talk through.',\
      '<h2 class="giant" style="left:74px;top:34px">0.828</h2>'\
      +T('lead',1180,84,650,'Our agreement is strong, and close to where we want it')\
      +T('stat',1180,232,350,'<b>0.819</b>with the screening flag')+T('stat',1560,232,300,'<b>0.85</b>our 30-day target')\
      +T('p',94,404,330,'Overall alpha, without the screening flag')\
      +f'<ul class="key" style="left:94px;top:838px"><li><i style="background:{YEL[0]};outline:2px solid {INK}"></i><b>783</b> matched exactly</li><li><i style="background:{BONE};outline:2px solid {INK}"></i><b>156</b> partly matched</li><li><i style="background:{ORG[0]};outline:2px solid {INK}"></i><b>137</b> to talk through</li></ul>'
    yield 'screening',INK,'#f2f1eb',screening(),'Card stacks showing contradictory screening rows: one for C1, 37 for C2 and one for C3.',\
      '<h2 style="left:90px;top:80px;font-size:96px">One screening gap<br><span class="q">easy to close</span></h2>'\
      +T('num',1450,88,300,'37')+T('num sm',706,432,90,'1','top:346px')+T('num sm',1612,0,90,'1','top:694px')\
      +T('p',94,650,440,'39 of 3,228 rows were marked out at screening but still had codes filled in. Our guide doesn’t cover that case yet.')\
      +f'<ul class="key" style="left:94px;top:884px"><li><i style="background:{ORG[0]}"></i>Marked out at screening</li><li><i style="background:{YEL[0]}"></i>Codes filled in anyway</li></ul>'
    rows=''
    for i,(c,a,n,why,fix) in enumerate(CODES):
        x=CX(i); rows+=T('code',x,622,290,f'Code {c}')+T('alpha',x,664,290,f'{a:.3f}')+T('cell',x,752,290,f'{n} uses')+T('cell',x,818,258,why)+T('cell',x,930,258,fix)
    yield 'codes',BONE,INK,codes(),'Five codes compared. Of ten beams, four pass for code 207, five for code 3, six for code 210, seven for code 209 and all ten for code 19.',\
      '<h2 class="mid" style="left:90px;top:66px">Four codes are where we split most</h2>'+T('p',1400,80,430,'Beams that get through show alpha, out of ten.')\
      +T('cell lab',90,684,200,'Alpha')+T('cell lab',90,752,200,'Times used')+T('cell lab',90,818,200,'Likely reason')+T('cell lab',90,930,200,'Next step')+rows
    m=''
    det={5:('Agree the screening rule. No new contradictions.',380),14:('Five examples per problem code, signed off by all three.',296),21:('Check progress. Interim alpha of 0.84.',310),30:('0.85 or higher without the screening flag.',232)}
    for d,name in MILE.items():
        x=day(d)[0]-13; t,w=det[d]; m+=T('step',round(x),872,w,f'<b>Day {d}</b><strong>{name}</strong>{t}')
    yield 'plan',LIL[0],INK,plan(),'A strip with thirty slots, one per day. Light drops through on days 5, 14, 21 and 30.',\
      '<h2 class="big" style="left:84px;top:64px">30 days<br>to 0.85</h2>'+m+T('mark',90,572,240,'<small>Today</small>0.828')+T('mark',1098,384,240,'0.84')+T('mark',1500,226,360,'0.85','font-size:128px')

CSS='''
  * { box-sizing:border-box; margin:0; padding:0; }
  html { scroll-snap-type:y proximity; }
  body { background:#0a0c0b; font-family:"Mona Sans","Instrument Sans",sans-serif; }
  /* Each slide is 1920 x 1080 and scales to the window. Scroll, or use the arrow keys. */
  .frame { position:relative; width:calc(1920px*var(--fit,1)); height:calc(1080px*var(--fit,1)); margin:0 auto 24px; overflow:hidden; scroll-snap-align:center; }
  .frame:last-of-type { margin-bottom:0; }
  .slide { position:absolute; left:0; top:0; width:1920px; height:1080px; transform-origin:0 0; transform:scale(var(--fit,1)); overflow:hidden; }
  .slide > * { position:absolute; }
  .art { inset:0; width:100%; height:100%; }
  h1,h2 { font-size:116px; line-height:1.02; letter-spacing:-.045em; font-weight:360; }
  .q { color:#7d8580; }
  .giant { font-size:384px; line-height:1; letter-spacing:-.065em; font-weight:400; }
  .mid { font-size:76px; font-weight:400; }
  .big { font-size:168px; line-height:.94; letter-spacing:-.055em; font-weight:400; }
  .lead { font-size:50px; line-height:1.12; letter-spacing:-.03em; font-weight:440; }
  .p,.stat,.key,.cell,.step { font-size:30px; line-height:1.35; }
  .stat b { display:block; font-size:84px; line-height:1.1; letter-spacing:-.045em; font-weight:400; }
  .key { list-style:none; line-height:1.55; }
  .key i { display:inline-block; width:15px; height:30px; margin:0 20px 0 2px; vertical-align:-5px; }
  .key b { font-weight:600; }
  .num { font-size:230px; line-height:1; letter-spacing:-.055em; font-weight:380; }
  .num.sm { font-size:100px; }
  .code { font-size:30px; font-weight:600; letter-spacing:-.01em; }
  .alpha { font-size:62px; line-height:1.1; letter-spacing:-.04em; font-weight:400; }
  .cell { font-size:26px; line-height:1.3; }
  .lab { font-weight:600; }
  .step { font-size:26px; line-height:1.28; }
  .step b { display:block; font-weight:440; }
  .step strong { display:block; font-size:32px; line-height:1.25; letter-spacing:-.02em; font-weight:620; margin-bottom:4px; }
  .mark { font-size:76px; line-height:1; letter-spacing:-.05em; font-weight:400; }
  .mark small { display:block; font-size:28px; letter-spacing:0; line-height:1.3; }
  @media (prefers-reduced-motion:no-preference) {
    .play .light { animation:fall .75s cubic-bezier(.5,0,.2,1) var(--d,0s) both; }
    @keyframes fall { from { clip-path:inset(0 0 100% 0); } to { clip-path:inset(0 0 0 0); } }
  }
  @media print { @page { size:1920px 1080px; margin:0; } .frame { width:1920px; height:1080px; margin:0; break-after:page; } .slide { transform:none; } * { print-color-adjust:exact; -webkit-print-color-adjust:exact; } }
'''
def build(slides,path,doc_title,css=CSS):
    font=base64.b64encode(open(os.path.join(HERE,'mona.woff2'),'rb').read()).decode(); body=''
    for n,bg,fg,svg,alt,text in slides:
        body+=f'\n<section class="frame" id="{n}"><div class="slide" style="background:{bg};color:{fg}">\n<svg class="art" viewBox="0 0 1920 1080" role="img" aria-label="{alt}">\n{svg}\n</svg>\n{text}\n</div></section>'
    open(os.path.join(HERE,'..',path),'w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{doc_title}</title>
<style>{css}</style></head><body>{body}
<script>
  const frames=[...document.querySelectorAll('.frame')];
  const fit=()=>document.documentElement.style.setProperty('--fit',Math.min(document.documentElement.clientWidth/1920,innerHeight/1080));
  addEventListener('resize',fit); fit();
  // Light falls once, the first time a slide is seen
  const seen=new IntersectionObserver(es=>es.forEach(e=>{{ if(e.isIntersecting){{ e.target.classList.add('play'); seen.unobserve(e.target); }} }}),{{threshold:.4}});
  frames.forEach(s=>seen.observe(s));
  addEventListener('keydown',e=>{{
    const step={{ArrowRight:1,ArrowDown:1,PageDown:1,' ':1,ArrowLeft:-1,ArrowUp:-1,PageUp:-1}}[e.key]; if(!step) return;
    e.preventDefault();
    const mid=innerHeight/2, gap=s=>{{const r=s.getBoundingClientRect();return Math.abs(r.top+r.height/2-mid)}};
    const now=frames.reduce((a,s,i)=>gap(s)<gap(frames[a])?i:a,0);
    frames[Math.max(0,Math.min(frames.length-1,now+step))].scrollIntoView({{block:'center'}});
  }});
</script>
<!-- Mona Sans, SIL Open Font License 1.1 -->
<style>@font-face{{font-family:"Mona Sans";font-weight:200 900;font-stretch:75% 125%;src:url(data:font/woff2;base64,{font}) format("woff2");}}</style>
</body></html>''')
if __name__=='__main__': build(slides(),'index.html','Where our coding lines up')
