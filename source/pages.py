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

# 2 ---- one tall page with 1,076 words: 48 full lines of 22, and a last line of 20.
#        It runs off the bottom of the slide, so the lines to talk about sit at the head, in full view.
def score():
    W,H,fold=760,1250,120; P=Iso(424,1014,1,1); g=sheet(P,0,W,H,fold,14,WHT); rnd=random.Random(3); n=0
    m=36; row=(H-2*m-8)/49
    hl=[];ink=[]
    for r in range(49):
        cnt=22 if r<48 else 20; right=W-fold-10 if m+r*row<fold else W-m  # lines beside the folded corner stop short of it
        ws=[rnd.uniform(.55,1.5) for _ in range(22)]; full=right-m; k=(full-21*7)/sum(ws)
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

# 4 ---- the gap between the three pages = 1 - alpha, to scale: far apart where we split, one neat pad where we agree
GAP_K=232
#          (row, from, to) marked by C1, C2, C3; the same passage only where the code works well
MARKS={'207':[(4,14,92),(1,60,136),(2,14,70)],'3':[(5,30,116),(2,14,96),(0,50,120)],'210':[(3,52,136),(3,14,80),(1,14,74)],'209':[(5,14,84),(0,60,136),(2,72,136)],'19':[(4,14,136)]*3}
def codes():
    g=[]; W,H,th=150,190,5
    for i,(c,a,*_r) in enumerate(CODES):
        gap=GAP_K*(1-a); P=Iso(CX(i),532-2*gap,1,1); good=a>.9
        def ties(k):   # dashed lines between matching corners show the gap
            return '' if good else ''.join(f'<line x1="{f(P(*q)[0])}" y1="{f(P(*q,(k-1)*gap+th)[1])}" x2="{f(P(*q)[0])}" y2="{f(P(*q,k*gap)[1])}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 6"/>' for q in ((0,0),(W,H-34)))
        for k,col in ((2,GRN),(1,('#ffffff','#d9d7cc','#ffffff','#bdbbb0')),(0,LIL)):
            z=k*gap; rnd=random.Random(40+3*i+k); g+=sheet(P,z,W,H,34,th,col,1.4)
            r0,x0,x1=MARKS[c][k]; g.append(quad(P,x0-5,x1+5,17+r0*23,34+r0*23,z,HI if good else ORG[0],1.2))
            for r in range(7):
                v=22+r*23; lo,hi=14,(W-60 if r==0 else W-44 if r==6 else W-14)
                for p,q in ([(lo,x0-14),(x0,x1),(x1+14,hi)] if r==r0 else [(lo,hi)]):
                    if q-p>10:
                        for m,n in words(rnd,p,q,12,34,7): g.append(quad(P,m,n,v,v+7,z,INK))
            if k: g.append(ties(k))
    for y in (738,802,914): g.append(f'<line x1="90" y1="{y}" x2="1830" y2="{y}" stroke="{INK}" stroke-width="1.5"/>')
    return '\n'.join(g)

# 5 ---- thirty pages, one per day, each a step higher
PX=lambda d:100+(d-1)*50.5
PY=lambda d:742-(d-1)*10.6
def plan():
    g=[]; floor=852
    beams=[]
    for d in MILE:
        x,y=PX(d)+7,PY(d); beams.append(f'<polygon points="{S([(x,y),(x+42,y+8),(x+42,floor),(x,floor)])}" fill="{HI}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>')
    g.append(light(beams,.2))
    for d in range(1,31):
        big=d in MILE; P=Iso(PX(d),PY(d)-(16 if big else 0),1,1); W,H=(72,104) if big else (66,96)
        g+=sheet(P,0,W,H,20,10 if big else 8,(YEL[0],YEL[1],'#fff2a0',YEL[1]) if big else WHT,1.4)
        for r in range(4): g.append(quad(P,10,(W-10,W-18,W-10,W-26)[r],16+r*17,22+r*17,0,INK))
    g.append(f'<line x1="90" y1="{floor}" x2="1830" y2="{floor}" stroke="{INK}" stroke-width="1.5"/>')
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
        x=CX(i); rows+=T('code',x,622,290,f'Code {c}')+T('alpha',x,664,290,f'{a:.3f}')+T('cell',x,752,290,f'{n} uses')+T('cell',x,818,258,why.replace('code 209','code&nbsp;209'))+T('cell',x,930,258,fix)
    yield 'codes',BONE,INK,codes(),'Five codes compared. Three pages per code sit further apart the more the coders split: widest for code 207, closed into one pad for code 19.',\
      '<h2 class="mid" style="left:90px;top:66px">Four codes are where we split most</h2>'+T('p',1510,80,330,'The wider the gap,<br>the more we split.')\
      +T('cell lab',90,684,200,'Alpha')+T('cell lab',90,752,200,'Times used')+T('cell lab',90,818,200,'Likely reason')+T('cell lab',90,930,200,'Next step')+rows
    m=''; det={5:('Agree the screening rule. No new contradictions.',380),14:('Five examples per problem code, signed off by all three.',296),21:('Check progress. Interim alpha of 0.84.',310),30:('0.85 or higher without the screening flag.',232)}
    for d,name in MILE.items(): t,w=det[d]; m+=T('step',round(PX(d)+7),872,w,f'<b>Day {d}</b><strong>{name}</strong>{t}')
    yield 'plan',LIL[0],INK,plan(),'Thirty pages, one per day, stepping upward. Days 5, 14, 21 and 30 are highlighted.',\
      '<h2 class="big" style="left:84px;top:64px">30 days<br>to 0.85</h2>'+m+T('mark',90,558,240,'<small>Today</small>0.828')+T('mark',1090,356,240,'0.84')+T('mark',1520,212,360,'0.85','font-size:128px')
PAGE_CSS=CSS+'  .pile { font-size:56px; line-height:1.1; letter-spacing:-.02em; word-spacing:.08em; font-weight:440; text-align:center; }\n'
if __name__=='__main__': build(page_slides(),'deck-pages.html','Where our coding lines up',PAGE_CSS)
