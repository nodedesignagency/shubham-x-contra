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

# 2 ---- a wall of 100 cubes, 10 by 10, filling the left side top to bottom. One per 1% of items: 73 blue, 27 orange
def wall():
    s=54; a=s*math.sqrt(3)/2; b=s/2; g=[]
    for r in range(10):
        row=[]
        for c in range(10):
            x,y=a+c*2*a,s+r*2*s
            t,l,rr=(BLU,DEEP,MID) if r*10+c<73 else (KIND['org'][0],*KIND['org'][1])
            row+=[poly([(x,y-s),(x+a,y-b),(x,y),(x-a,y-b)],t),poly([(x-a,y-b),(x,y),(x,y+s),(x-a,y+b)],l),poly([(x,y),(x+a,y-b),(x+a,y+b),(x,y+s)],rr)]
        g.append(f'<g class="arrive" style="--x:{-160-r*40}px;--y:0px">'+''.join(row)+'</g>')
    g+=[f'<line x1="1040" y1="{y}" x2="1832" y2="{y}" stroke="{OFF}" stroke-width="2"/>' for y in (812,902)]
    return '\n'.join(g)

# 3 ---- one line across the middle. Every tower is 1.0 long: alpha rises above the line, the gap to full agreement hangs below
CODES=[('19',.977,'Clear to all of us'),('209',.667,'Unclear as a second code'),('210',.616,'Mixed up with 209'),('3',.486,'Too broad'),('207',.403,'Rarely comes up')]
CX=lambda i:88+i*350; LINE,LONG,R3=640,500,80
def codes():
    k=View(0,0,.52).h; g=[poly([(0,LINE),(1920,LINE),(1920,1080),(0,1080)],'#f7b5ff')]
    for i,(_,a,_) in enumerate(CODES):
        gap=LONG*(1-a)      # colors change exactly on the line, measured at the side edges
        g.append(f'<g class="arrive" style="--x:0px;--y:{(-1)**i*(90+i*30)}px">'+tower(CX(i)+R3,LINE+gap,R3,[('org',gap/k,0),('blu',LONG*a/k,0)])+'</g>')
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
    yield 'result',AUB,OFF,wall(),'A wall of 100 cubes, one for each percent of items. 73 are blue and 27 are orange.',\
      '<h2 class="claim" style="left:1036px;top:76px;width:800px">All three of us gave<br>the same codes on</h2><div class="big" style="left:1026px;top:216px">72.8<span style="margin-left:.035em">%</span></div>'\
      +'<h2 class="claim" style="left:1036px;top:596px;width:800px">of our 1,076 items</h2>'+T('quiet',1040,682,700,'Each cube is 1%')\
      +T('fact',1040,812,792,'<span>Overall alpha</span><b>0.828</b>')+T('fact',1040,902,792,'<span>With the screening flag</span><b>0.819</b>')
    t=''.join(T('score',CX(i)+2*R3+22,LINE-118,170,f'<strong>Code {c}</strong><b>{a:.3f}</b>')+T('score',CX(i)+2*R3+22,LINE+18,158,why) for i,(c,a,why) in enumerate(CODES))
    yield 'codes',OFF,AUB,codes(),'Five towers of equal length cross one line. The blue part above the line is agreement and the orange part below is the gap: code 19 at 0.977, code 209 at 0.667, code 210 at 0.616, code 3 at 0.486 and code 207 at 0.403.',\
      f'<h2 style="left:{CX(1)-4}px;top:66px;font-size:116px;line-height:1.02;white-space:nowrap">Four codes we read differently</h2>'+T('p',94,900,560,'Above the line, we agree.<br>Below it, we split.')+t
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
  .fact { height:90px; display:flex; justify-content:space-between; align-items:center; font-size:30px; } .fact b { font:400 48px/1 "Source Serif 4",serif; letter-spacing:-.03em; }
  .big { font:360 358px/1 "Source Serif 4",serif; letter-spacing:-.055em; }
  .claim { font-size:62px; line-height:1.08; letter-spacing:-.03em; } .quiet { font-size:26px; line-height:1.3; color:#cdb6bd; }
  .stat { font-size:26px; line-height:1.3; } .stat b { display:block; font:400 70px/1.15 "Source Serif 4",serif; letter-spacing:-.03em; }
  .score { font-size:26px; line-height:1.28; text-wrap:balance; } .score strong { display:block; font-weight:400; } .score b { display:block; font:380 66px/1.08 "Source Serif 4",serif; letter-spacing:-.04em; }
  .note { font-size:26px; line-height:1.32; } .note b { display:block; font-weight:650; }
  .outcome { font-size:30px; line-height:1.35; } .outcome b { display:block; font:380 96px/1.15 "Source Serif 4",serif; letter-spacing:-.04em; }
  .who { font:360 150px/1 "Source Serif 4",serif; letter-spacing:-.05em; color:#340716; }
  .point { font:400 44px/1.12 "Source Serif 4",serif; letter-spacing:-.02em; text-wrap:balance; color:#340716; } .point small { display:block; font:400 26px/1.3 "Instrument Sans",sans-serif; letter-spacing:0; color:#340716; margin-bottom:10px; }
'''
if __name__=='__main__': build(deck,css=V2,title_text='How our answers stack up')
