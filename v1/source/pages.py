"""Second version of the deck: highlighted pages instead of punched cards. Run: python3 pages.py"""
import random
from deck import *
HI=YEL[0]
def quad(P,a,b,c,d,z,fill,sw=0): 
    ps=[P(a,c,z),P(b,c,z),P(b,d,z),P(a,d,z)]
    return poly(ps,fill,sw) if sw else f'<polygon points="{S(ps)}" fill="{fill}"/>'
def sheet(P,z,W,H,fold,th,cols,sw=1.5,flap=True):
    """One page in card space: u is the line direction, v runs from the foot to the head of the page."""
    g=[poly([P(0,0,z),P(W,0,z),P(W,0,z+th),P(0,0,z+th)],cols[1],sw),poly([P(W,0,z),P(W,H-fold,z),P(W,H-fold,z+th),P(W,0,z+th)],cols[3],sw)]
    g.append(poly([P(0,0,z),P(W,0,z),P(W,H-fold,z),P(W-fold,H,z),P(0,H,z)],cols[0],sw))
    if fold and flap: g.append(poly([P(W,H-fold,z),P(W-fold,H,z),P(W-fold,H-fold,z)],cols[2],sw))
    return g
def words(rnd,a,b,lo,hi,gap):
    out=[];x=a
    while x<b-lo*.6:
        w=min(rnd.uniform(lo,hi),b-x); out.append((x,x+w)); x+=w+gap
    if out: out[-1]=(out[-1][0],b)
    return out

# 1 ---- three readings of one page; 8 of 11 marked passages match (72.7%)
SHARED=[(0,330,436),(1,180,290),(2,40,250),(3,390,560),(5,60,300),(7,330,540),(9,60,330),(11,250,470)]
OWN=[(8,60,230),(0,180,300),(1,410,555)]
def title():
    W,H,gap,row=600,700,245,46; P=Iso(890,338,1,1); g=[]
    vv=lambda r:44+r*row
    def page(k):
        z=k*gap; c=sheet(P,z,W,H,92,9,CODERS[k]); rnd=random.Random(11)
        for r,a,b in SHARED: c.append(quad(P,a-9,b+9,vv(r)-5,vv(r)+25,z,HI,1.3))
        r,a,b=OWN[k]; c.append(quad(P,a-9,b+9,vv(r)-5,vv(r)+25,z,ORG[0],1.3))
        for r in range(14):
            lo=170 if r<2 else 40; hi=W-40 if r<12 else W-130
            if r in (6,10): hi=330
            # break the line at every marked passage, so highlights always cover whole words
            cuts=sorted((a,b) for q,a,b in SHARED+OWN if q==r); x=lo; run=[]
            for a,b in cuts: run+=[(x,a-20),(a,b)]; x=b+20
            for p,q in run+[(x,hi)]:
                if q-p>14:
                    for a,b in words(rnd,p,q,22,74,11): c.append(quad(P,a,b,vv(r)+5,vv(r)+15,z,INK))
        x,y=P(34,30,z); c.append(f'<text transform="matrix({U[0]} {U[1]} {-V[0]} {-V[1]} {f(x)} {f(y)})" font-size="86" font-weight="480" letter-spacing="-4" fill="{INK}">C{k+1}</text>')
        return '\n'.join(c)
    def links(k):
        c=[]
        for r,a,b in sorted(SHARED,key=lambda m:-m[0]):
            v=vv(r)+10; a-=9; b+=9; z0,z1=(k-1)*gap,k*gap
            c.append(f'<polygon points="{S([P(a,v,z0),P(b,v,z0),P(b,v,z1),P(a,v,z1)])}" fill="{HI}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>')
        return light(c,.35+.5*(k-1))
    for k in (2,1,0):
        g.append(page(k))
        if k: g.append(links(k))
    return '\n'.join(g)

# 2 ---- one tall page with 1,076 words: 38 full lines of 28, and a last line of 12.
#        It runs off the bottom of the slide, so the lines to talk about sit at the head, in full view.
def score():
    W,H,fold=760,980,112; P=Iso(592,940,1,1); g=sheet(P,0,W,H,fold,14,WHT); rnd=random.Random(3); n=0
    m=36; row=(H-2*m-8)/39
    hl=[];ink=[]
    for r in range(39):
        cnt=28 if r<38 else 12; right=W-fold-10 if m+r*row<fold else W-m  # lines beside the folded corner stop short of it
        ws=[rnd.uniform(.55,1.5) for _ in range(28)]; full=right-m; k=(full-27*7)/sum(ws)
        x=m; v=H-m-(r+1)*row
        for w in ws[:cnt]:
            w*=k; c=ORG[0] if n<137 else LIL[0] if n<293 else HI
            hl.append(quad(P,x-3.7,x+w+3.7,v+1.5,v+row-3,0,c)); ink.append(quad(P,x,x+w,v+row*.36,v+row*.36+5,0,INK)); x+=w+7; n+=1
    assert n==1076
    return '\n'.join(g+hl+ink)

# 3 ---- one sheet per contradictory row; three piles on one baseline, the same gap apart
PILE_K,PILE_X,PILE_GAP,PILE_Y=.742,544,52,822
PILE_W=(330*U[0]+380*V[0])*PILE_K
pile_x=lambda k:PILE_X+k*(PILE_W+PILE_GAP)
def screening():
    W,H,th=330,380,13; rnd=random.Random(7); g=[]
    for k,n in enumerate((1,37,1)):
        bx,by=pile_x(k),PILE_Y; L=[]
        for i in range(n):
            j,q=(0,0) if i in (0,n-1) else (rnd.uniform(-5,5),rnd.uniform(-2,2))
            L+=sheet(Iso(bx+j,by-i*th+q,PILE_K,PILE_K),0,W,H,54,th,CODERS[k],1.3,i==n-1)
        P=Iso(bx,by-(n-1)*th,PILE_K,PILE_K); r2=random.Random(5)
        L.append(quad(P,28,64,H-70,H-34,0,ORG[0],1.6))
        for a,b in (((36,H-62),(56,H-42)),((36,H-42),(56,H-62))): L.append(line2(P(*a),P(*b),4))
        L.append(quad(P,80,190,H-59,H-46,0,INK))
        for r in range(7):
            v=H-116-r*34
            if r in (1,2,5): L.append(quad(P,22,(230,170,290)[(1,2,5).index(r)],v-6,v+17,0,HI,1.2))
            for a,b in words(r2,28,W-28 if r<6 else W-130,14,46,8): L.append(quad(P,a,b,v+1,v+9,0,INK))
        g.append('<g>'+'\n'.join(L)+'</g>')
    return '\n'.join(g)
def line2(p,q,w): return f'<line x1="{f(p[0])}" y1="{f(p[1])}" x2="{f(q[0])}" y2="{f(q[1])}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'

# 4 ---- one picture per code, each showing why coders split on it
PAPER=('#ffffff','#d9d7cc','#f3f1e8','#bdbbb0')
def circ(x,y,r,fill,st,sw): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'
def flat_text(P,u,v,z,size,t,fill=INK):
    x,y=P(u,v,z); return f'<text transform="matrix({U[0]} {U[1]} {-V[0]} {-V[1]} {f(x)} {f(y)})" font-size="{size}" font-weight="560" letter-spacing="{-.035*size:.1f}" fill="{fill}">{t}</text>'
def lines(P,z,W,H,seed,rows=8,pitch=24,v0=20,skip={},lo=14,short=0):
    """Rows of words. skip={row:(from,to)} breaks a row cleanly around a marked passage."""
    rnd=random.Random(seed); g=[]
    for r in range(rows):
        v=v0+r*pitch; hi=W-14-(34 if v+8>H-36 else 0)-(short if r==0 else 0)
        parts=[(lo,skip[r][0]-9),skip[r],(skip[r][1]+9,hi)] if r in skip else [(lo,hi)]
        for p,q in parts:
            if q-p>8:
                for m,n in words(rnd,p,q,12,34,7): g.append(quad(P,m,n,v,v+7,z,INK))
    return g
def codes():
    # every page is the same size and thickness, standing on the same line
    y0,W,H,FO,th=482,142,178,30,8; g=[]; PIT=23; row=lambda r:16+r*PIT
    page=lambda P,z=0,cols=PAPER,fold=FO:sheet(P,z,W,H,fold,th,cols)
    text=lambda P,seed,skip={},short=40:lines(P,0,W,H,seed,7,PIT,16,skip,12,short)
    at=lambda i,dx=0:Iso(CX(i)+dx,y0,1,1)
    # 207, rare: the magnifier shows one marked word among plenty of others
    P=at(0); g+=page(P); g+=text(P,8)
    cx,cy=CX(0)+116,y0-44; R=54; k=math.sqrt(.5); e=52
    hx,hy=cx+R*k,cy+R*k
    g.append(f'<line x1="{f(hx)}" y1="{f(hy)}" x2="{f(hx+e)}" y2="{f(hy+e)}" stroke="{INK}" stroke-width="24" stroke-linecap="round"/><line x1="{f(hx)}" y1="{f(hy)}" x2="{f(hx+e)}" y2="{f(hy+e)}" stroke="{LIL[0]}" stroke-width="19" stroke-linecap="round"/>')
    g.append(circ(cx,cy,R,'#ffffff',INK,17)); g.append(circ(cx,cy,R,'none',LIL[0],12))
    L=Iso(cx,cy,1,1); inside=lambda u,v:math.hypot(u*U[0]+v*V[0],u*U[1]+v*V[1])<R-13
    def chord(v,h):   # how much of a line fits inside the lens
        us=[u for u in range(-90,91) if inside(u,v) and inside(u,v+h)]; return (us[0],us[-1]) if us else None
    g.append(quad(L,-25,25,-13,13,0,ORG[0],1.4)); g.append(quad(L,-18,18,-5,5,0,INK))
    for v,gaps in ((-61,(8,)),(-33,(-22,20)),(-5,(-31,31)),(23,(-14,)),(51,(4,))):
        c=chord(v,10)
        if not c: continue
        cuts=[c[0]]+[x for g0 in gaps for x in (g0-5,g0+5)]+[c[1]]
        for p,q in zip(cuts[::2],cuts[1::2]):
            if v==-5 and p<0<q: continue
            if q-p>5: g.append(quad(L,p,q,v,v+10,0,INK))
    # 3, too broad: the highlighter has covered almost the whole page
    P=at(1); g+=page(P)
    for r,(p,q) in enumerate(((-10,138),(4,154),(-13,146),(5,157),(-8,148))): g.append(quad(P,p,q,row(r)+15,row(r)+38.6,0,ORG[0],1.2))
    g+=text(P,19,short=50)
    tx,ty=P(140,row(4)+27); an=math.radians(-66); d=(math.cos(an),math.sin(an)); n=(-d[1],d[0]); m=.88
    q=lambda t,o:(tx+(d[0]*t+n[0]*o)*m,ty+(d[1]*t+n[1]*o)*m)
    g.append(poly([q(0,-3),q(0,11),q(24,15),q(24,-15)],ORG[0])); g.append(poly([q(24,-17),q(24,17),q(46,22),q(46,-22)],INK))
    g.append(poly([q(46,-22),q(46,22),q(158,22),q(158,-22)],LIL[0])); g.append(poly([q(46,6),q(46,22),q(158,22),q(158,6)],LIL[1])); g.append(poly([q(158,-22),q(158,22),q(170,18),q(170,-18)],LIL[3]))
    # 210, overlap: two code pages sharing the same ground
    du,dv=36,42; P=at(2,-4); Q=lambda u,v,z=0:P(u+du,v+dv,z)
    g+=page(P,0,PAPER,0); g+=page(Q,-9,LIL)
    g.append(poly([Q(0,0,-9),Q(W-du,0,-9),Q(W-du,H-dv,-9),Q(0,H-dv,-9)],ORG[0]))
    g+=[quad(Q,p,q_,v,v+7,-9,INK) for v,ws in ((14,((10,38),(45,62),(69,94))),(37,((10,28),(35,60),(67,86))),(60,((10,44),(51,70),(77,96))),(83,((10,30),(37,66),(73,92))),(106,((10,36),(43,58)))) for p,q_ in ws]
    g.append(flat_text(P,8,9,0,34,'209')); g.append(flat_text(Q,8,H-dv+9,-9,34,'210'))
    # 209, unclear second tag: the first tab is firm, the second is faint and unsure
    P=at(3); FAINT='#ffc4ae'; a4,b4=(12,100); a1,b1=(12,92)
    faint=lambda ps:f'<polygon points="{S(ps)}" fill="{FAINT}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 5" stroke-linejoin="round"/>'
    tab=lambda v:[P(W-2,v-24),P(W+50,v-24),P(W+50,v+24),P(W-2,v+24)]
    g.append(poly(tab(114),YEL[0])); g.append(faint(tab(45))); g+=page(P)
    g.append(quad(P,a4-5,b4+5,row(4)-6,row(4)+13,0,YEL[0],1.3)); g.append(faint([P(a1-5,row(1)-6),P(b1+5,row(1)-6),P(b1+5,row(1)+13),P(a1-5,row(1)+13)]))
    g+=text(P,31,{4:(a4,b4),1:(a1,b1)})
    g.append(flat_text(P,W+18,101,0,38,'1')); g.append(flat_text(P,W+15,32,0,38,'?'))
    # 19, works well: one clean page, one clear mark
    P=at(4); g+=page(P); g.append(quad(P,7,W-7,row(3)-7,row(3)+14,0,YEL[0],1.5)); g+=text(P,52,{3:(12,W-12)},50)
    for y in (738,802,914): g.append(f'<line x1="90" y1="{y}" x2="1830" y2="{y}" stroke="{INK}" stroke-width="1.5"/>')
    return '\n'.join(g)

# 5 ---- a line graph: five evenly spaced checkpoints across, alpha to scale up the side.
#        Only days 0, 21 and 30 have a set score; days 7 and 14 sit on the straight path between.
FLOOR=852; DAYS=(0,7,14,21,30); GX=lambda d:230+DAYS.index(d)*335; GY=lambda a:FLOOR-(a-.82)*16500
SCORE={0:.828,21:.84,30:.85}
path_y=lambda d:GY(.828+(.84-.828)*DAYS.index(d)/3) if d<=21 else GY(.85)
def plan():
    g=[]; soft='#8f6fe0'
    for a in (.83,.84): g.append(f'<line x1="158" y1="{f(GY(a))}" x2="1830" y2="{f(GY(a))}" stroke="{soft}" stroke-width="2"/>')
    g.append(f'<line x1="158" y1="{f(GY(.85))}" x2="1830" y2="{f(GY(.85))}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="12 9"/>')
    g.append(f'<line x1="158" y1="{FLOOR}" x2="1830" y2="{FLOOR}" stroke="{INK}" stroke-width="2"/>')
    for d in DAYS: g.append(f'<line x1="{f(GX(d))}" y1="{FLOOR}" x2="{f(GX(d))}" y2="{FLOOR-18}" stroke="{INK}" stroke-width="2"/>')
    for d in DAYS: g.append(f'<line x1="{f(GX(d))}" y1="{f(path_y(d))}" x2="{f(GX(d))}" y2="{FLOOR-18}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 7"/>')
    pts=' '.join(f'{f(GX(d))},{f(path_y(d))}' for d in (0,21,30))
    for c,w in ((INK,27),(HI,23)): g.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    for d in DAYS:
        W,H=72,100; ox,oy=(W*U[0]+H*V[0])/2,(W*U[1]+H*V[1])/2; P=Iso(GX(d)-ox,path_y(d)-oy,1,1); g+=sheet(P,0,W,H,20,9,WHT,1.4)
        for r in range(4): g.append(quad(P,11,(W-11,W-19,W-11,W-27)[r],17+r*18,24+r*18,0,INK))
    return '\n'.join(g)

def page_slides():
    yield 'title',INK,'#f2f1eb',title(),'Three stacked pages, one per coder. Yellow highlights link through wherever all three marked the same passage. Orange marks a passage only one coder marked.',\
      '<h1 style="left:90px;top:80px;font-size:100px;white-space:nowrap">Where our coding<br>lines up <span class="q">and where<br>it doesn’t yet</span></h1>'+T('p',94,832,480,'One page per coder. Yellow runs through wherever all three marked the same thing: 72.8% of items.')
    yield 'score',HI,INK,score(),'A page of 1,076 words, one per item: 783 matched exactly, 156 partly matched and 137 to talk through.',\
      '<h2 class="giant" style="left:74px;top:34px">0.828</h2>'+T('lead',1180,84,650,'Our agreement is strong, and close to where we want it')\
      +T('stat',1180,232,350,'<b>0.819</b>with the screening flag')+T('stat',1560,232,300,'<b>0.85</b>our 30-day target')+T('p',94,436,330,'Overall alpha, without the screening flag')\
      +'<ul class="key" style="left:94px;top:858px">'+''.join(f'<li><i style="background:{c};outline:2px solid {INK}"></i>{t}</li>' for c,t in ((HI,'<b>783</b> matched exactly'),(LIL[0],'<b>156</b> partly matched'),(ORG[0],'<b>137</b> to talk through')))+'</ul>'
    yield 'screening',INK,'#f2f1eb',screening(),'Piles of pages showing contradictory screening rows: one for C1, 37 for C2 and one for C3.',\
      '<h2 style="left:90px;top:80px;font-size:96px">One screening gap<br><span class="q">easy to close</span></h2>'\
      +''.join(T('pile',round(pile_x(k)),944,round(PILE_W),t) for k,t in enumerate(('C1: 1','C2: 37','C3: 1')))\
      +T('p',94,326,640,'39 of 3,228 rows were marked out at screening but still had codes filled in. Our guide doesn’t cover that case yet.')\
      +f'<ul class="key" style="left:94px;top:904px"><li><i style="background:{ORG[0]}"></i>Marked out at screening</li><li><i style="background:{HI}"></i>Codes filled in anyway</li></ul>'
    rows=''
    for i,(c,a,n,why,fix) in enumerate(CODES):
        x=CX(i); rows+=T('code',x,576,290,f'Code {c}')+T('alpha',x,634,290,f'{a:.3f}')+T('cell',x,752,290,f'{n} uses')+T('cell',x,818,258,why.replace('code 209','code&nbsp;209'))+T('cell',x,930,258,fix)
    yield 'codes',BONE,INK,codes(),'Five pictures. Code 207: a magnifier picks out one marked word among many. Code 3: a page almost fully highlighted. Code 210: two overlapping pages. Code 209: one firm tab and one uncertain tab. Code 19: one clean page with one clear mark.',\
      '<h2 style="left:90px;top:80px;font-size:96px">Four codes are<br>where we split most</h2>'+T('p',1030,232,800,'Each picture shows why, and what good looks like.','text-align:right;white-space:nowrap')\
      +T('cell lab',90,654,200,'Alpha')+T('cell lab',90,752,200,'Times used')+T('cell lab',90,818,200,'Likely reason')+T('cell lab',90,930,200,'Next step')+rows
    m=''; det={0:('Today','Our starting point, before any changes.',280),7:('Calibration session','Agree the screening rule, no new contradictions.',310),14:('Gold-standard set','Five agreed examples per problem code.',280),21:('Re-code 50 items','Check progress on a shared sample.',280),30:('Final review','Share the result with our sponsor.',260)}
    for d,(name,t,w) in det.items(): m+=T('step',round(GX(d)),872,w,f'<b>Day {d}</b><strong>{name}</strong>{t}')
    m+=''.join(T('axis',90,round(GY(a))-17,90,f'{a:.2f}') for a in (.82,.83,.84,.85))+T('axis',158,round(GY(.85))-44,200,'Target')
    m+=''.join(T('mark',round(GX(d))-100,round(path_y(d))-128,200,f'{a:g}' if d else '0.828') for d,a in SCORE.items())
    yield 'plan',LIL[0],INK,plan(),'Line graph of planned overall alpha: 0.828 today, 0.84 on day 21 and 0.85 on day 30, reaching the target line.',\
      '<h2 style="left:88px;top:72px;font-size:120px">30 days to 0.85</h2>'+T('p',1030,149,800,'Planned overall alpha, without the screening flag','text-align:right')+m
PAGE_CSS=CSS+'  .axis { font-size:26px; line-height:1.3; }\n  #plan .mark { text-align:center; }\n  .alpha { font-size:60px; letter-spacing:-.02em; }\n  .pile { font-size:56px; line-height:1.1; letter-spacing:-.02em; word-spacing:.08em; font-weight:440; text-align:center; }\n'
if __name__=='__main__': build(page_slides(),'inter-coder-agreement-deck-v1.html','Where our coding lines up',PAGE_CSS)
