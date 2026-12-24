"""Deck v2, "How our answers stack up". Run: python3 deck_v2.py  ->  ../inter-coder-agreement-deck-v2.html"""
from v2 import *
from titles import solid, rounded
from towers import towers, on_wall, KIND, TITLE, SLIP
MID,DEEP='#5b7eea','#3f63d6'
def tower(x,y,R,levels,tilt=.52,slide=0):
    """Corner-on tower. levels = (color name, height, slid forward?) from the bottom up."""
    V=View(x,y,tilt); z=0; g=[]
    for kind,h,odd in levels:
        s=slide if odd else 0; top,sides=KIND[kind]
        g+=block(V,[(-R-s*.72,s*.72),(-s*.72,R+s*.72),(R-s*.72,s*.72),(-s*.72,-R+s*.72)],z,z+h,top,sides); z+=h
    return ''.join(g)

# 2 ---- 100 cubes, 20 across and 5 down, edge to edge. One per 1% of items: 73 blue, 27 orange
def wall():
    a=1920/20/2; s=2*a/math.sqrt(3); b=s/2; y0=1080-10*s; rows=[]
    for r in range(5):
        g=[]
        for c in range(20):
            x,y=a+c*2*a,y0+s+r*2*s
            t,l,rr=(BLU,DEEP,MID) if r*20+c<73 else (KIND['org'][0],*KIND['org'][1])
            g+=[poly([(x,y-s),(x+a,y-b),(x,y),(x-a,y-b)],t),poly([(x-a,y-b),(x,y),(x,y+s),(x-a,y+b)],l),poly([(x,y),(x+a,y-b),(x+a,y+b),(x,y+s)],rr)]
        rows.append(f'<g class="arrive" style="--x:0px;--y:{120+r*70}px">'+''.join(g)+'</g>')
    rows+=[f'<line x1="1172" y1="{y}" x2="1832" y2="{y}" stroke="{OFF}" stroke-width="2"/>' for y in (364,424)]
    return '\n'.join(rows)

# 3 ---- a staircase: tower height = alpha, to scale from the bottom edge. Orange needs work, blue works
CODES=[('207',.403,'Rarely comes up'),('3',.486,'Too broad'),('210',.616,'Mixed up with 209'),('209',.667,'Unclear as a second code'),('19',.977,'Clear to all of us')]
CX=lambda i:90+i*364; R3,SCALE=142,650
text_y=lambda a:round(1080-SCALE*a-R3*.52)-212
def codes():
    k=View(0,0,.52).h; g=[]
    for i,(c,a,_) in enumerate(CODES):
        x,level,dot=CX(i),1080-SCALE*a,text_y(a)+206      # the dotted line lands on the exact score height
        lead=f'<circle cx="{x+6}" cy="{dot}" r="6" fill="{AUB}"/><line x1="{x+6}" y1="{dot+14}" x2="{x+6}" y2="{f(level-6)}" stroke="{AUB}" stroke-width="2.5" stroke-dasharray="2.5 7"/>'
        g.append(f'<g class="arrive" style="--x:0px;--y:{160+i*110}px">{lead}{tower(x+R3,1080,R3,[("org" if a<.8 else "blu",SCALE*a/k,0)])}</g>')
    return '\n'.join(g)

# 4 ---- one row of three answers per side, like a row across the title towers: two match, or none do
def settle():
    k=View(0,0,.52).h; R,H=122,168; g=[poly([(960,0),(1920,0),(1920,1080),(960,1080)],'#f7b5ff')]
    for x0,row in ((88,(('blu','207',0),('blu','207',0),('org','3',46))),(1048,(('org','207',-22),('org','3',46),('org','210',-44)))):
        for n,(kind,code,dy) in enumerate(row):
            x=x0+R+n*(2*R+25)-(25 if x0==88 and n==1 else 0); y=646+dy   # the matching pair touches
            g.append(f'<g class="arrive" style="--x:0px;--y:{90+n*60}px">'+tower(x,y,R,[(kind,H/k,0)])+on_wall(View(x,y,.52),0,R,R,0,H/k/2,74,code,AUB)+'</g>')
    return '\n'.join(g)

# 5 ---- an open table. Each row grows out of one block of the tower; the ruler shows screening slips, 0 to 39
FEED=[('C1','Very precise on clear codes','Match the team on code 3'),('C2','Reads content like the rest of us','Check screening before coding'),('C3','Nearly spotless on screening','Tell codes 209 and 210 apart')]
SLIPS=(1,37,1); ROW=lambda i:384+i*230; TX=(430,596,1000,1420)      # rows, and where the four columns start
def people():
    k=View(0,0,.52).h; h=230; R=140
    g=[tower(88+R,ROW(3)+60,R,[('aub',(h+60)/k,0),('pnk',h/k,0),('blu',h/k,0)])]
    for i,n in enumerate(SLIPS):
        y=ROW(i); b=y+176; x0,x1=TX[3],1830
        g.append(f'<line x1="{88+2*R}" y1="{y}" x2="{x1}" y2="{y}" stroke="{AUB}" stroke-width="2"/>')
        g.append(f'<path d="M{x0} {b-34}V{b}H{x1}V{b-34}M{(x0+x1)/2} {b-16}V{b}" fill="none" stroke="{AUB}" stroke-width="2"/>')
        g.append(tower(x0+(x1-x0)*n/39,b-5,8.5,[('org',42/k,0)]))
    return '\n'.join(g)

def deck():
    yield 'title',BLU,AUB,towers(),'Three towers of colored blocks, one per coder. In three rows, two towers show the same code and an orange block with a different code slips out of the third.',TITLE
    yield 'result',AUB,OFF,wall(),'100 cubes, one for each percent of items. 73 are blue and 27 are orange.',\
      '<h2 class="claim" style="left:1168px;top:100px;width:700px;font-size:64px;line-height:1.08">of items got the same codes<br>from all three of us</h2><div class="big" style="left:72px;top:36px">72.8<span style="margin-left:.035em">%</span></div>'\
      +T('fact',1172,364,660,'<span>Overall alpha</span><b>0.828</b>')+T('fact',1172,424,660,'<span>With the screening flag</span><b>0.819</b>')+T('quiet',94,438,700,'Each cube is 1% of our 1,076 items')
    t=''.join(T('score',CX(i),text_y(a),330,f'<strong>Code {c}</strong><b>{a:.3f}</b>{why}') for i,(c,a,why) in enumerate(CODES))
    yield 'codes',OFF,AUB,codes(),'Five towers whose height is the alpha score. Four are orange: code 207 at 0.403, code 3 at 0.486, code 210 at 0.616 and code 209 at 0.667. Code 19 is blue, at 0.977.',\
      '<h2 style="left:88px;top:74px;font-size:116px;line-height:1.02">Four codes we<br>read differently</h2>'+T('p',94,342,600,'Alpha for each code. 1 is full agreement.')+t
    side=lambda x,head,n,line:f'<h2 style="left:{x-4}px;top:74px;font-size:124px;line-height:1.02">{head}</h2>'+T('outcome',x,826,780,f'<b>{n} of items</b>{line}')
    yield 'settle',BLU,AUB,settle(),'Two sides. On the left, two of three blocks show code 207, so we keep the shared answer: 87% of items. On the right, all three blocks show different codes, so we review it together: 13% of items.',\
      side(92,'Two agree,<br>it’s in.','87%','We keep the shared answer.')+side(1052,'If not,<br>we talk.','13%','We review them together each week.')
    t=''.join(T('col',x,326,400,h) for x,h in zip(TX,('Coder','Strength','Next step','Screening slips')))
    for i,(n,up,nxt) in enumerate(FEED):
        y=ROW(i)+34; t+=T('item',TX[0],y,150,n)+T('item',TX[1],y,370,up)+T('item',TX[2],y,370,nxt)+T('item',TX[3],y,400,f'{SLIPS[i]} of 39')
    yield 'people',OFF,AUB,people(),'A table with one row per coder: a strength, a next step and screening slips. C1 has 1 of 39, C2 has 37 and C3 has 1.',\
      '<h2 style="left:86px;top:74px;font-size:116px;line-height:1.02">What each of us takes away</h2>'+t
V2=CSS+SLIP+'''  .col { font-size:26px; line-height:1.3; color:#7a5560; } .item { font:400 40px/1.14 "Source Serif 4",serif; letter-spacing:-.02em; text-wrap:balance; }
  .p,.note,.stat,.out { text-wrap:balance; }
  .fact { height:60px; display:flex; justify-content:space-between; align-items:center; font-size:26px; } .fact b { font:400 38px/1 "Source Serif 4",serif; letter-spacing:-.03em; }
  .big { font:360 430px/1 "Source Serif 4",serif; letter-spacing:-.055em; }
  .claim { font-size:62px; line-height:1.08; letter-spacing:-.03em; } .quiet { font-size:26px; line-height:1.3; color:#cdb6bd; }
  .stat { font-size:26px; line-height:1.3; } .stat b { display:block; font:400 70px/1.15 "Source Serif 4",serif; letter-spacing:-.03em; }
  .score { font-size:28px; line-height:1.3; } .score strong { display:block; font-weight:400; font-size:30px; } .score b { display:block; font:380 96px/1.1 "Source Serif 4",serif; letter-spacing:-.04em; }
  .note { font-size:26px; line-height:1.32; } .note b { display:block; font-weight:650; }
  .outcome { font-size:30px; line-height:1.35; } .outcome b { display:block; font:380 96px/1.15 "Source Serif 4",serif; letter-spacing:-.04em; }
  .who { font:360 150px/1 "Source Serif 4",serif; letter-spacing:-.05em; color:#340716; }
  .point { font:400 44px/1.12 "Source Serif 4",serif; letter-spacing:-.02em; text-wrap:balance; color:#340716; } .point small { display:block; font:400 26px/1.3 "Instrument Sans",sans-serif; letter-spacing:0; color:#340716; margin-bottom:10px; }
'''
if __name__=='__main__': build(deck,css=V2,title_text='How our answers stack up')
