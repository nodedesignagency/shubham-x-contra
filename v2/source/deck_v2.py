"""Deck v2, "How our answers stack up". Run: python3 deck_v2.py  ->  ../inter-coder-agreement-deck-v2.html"""
from v2 import *
from titles import solid, rounded
from towers import towers, KIND
MID,DEEP='#5b7eea','#3f63d6'
def tower(x,y,R,levels,tilt=.52,slide=0):
    """Corner-on tower. levels = (color name, height, slid forward?) from the bottom up."""
    V=View(x,y,tilt); z=0; g=[]
    for kind,h,odd in levels:
        s=slide if odd else 0; top,sides=KIND[kind]
        g+=block(V,[(-R-s*.72,s*.72),(-s*.72,R+s*.72),(R-s*.72,s*.72),(-s*.72,-R+s*.72)],z,z+h,top,sides); z+=h
    return ''.join(g)

# 2 ---- 100 cubes, one per 1% of items: 73 matched in blue, 27 did not in orange
def wall():
    s=57; w=s*math.sqrt(3); x0,y0=856,144; cells=[(r,c) for r in range(10) for c in range(10)]
    odd=set(sorted(cells,key=lambda q:(-(q[0]*1.0+q[1]*.8),q))[:27]); assert len(cells)-len(odd)==73
    rows=[]
    for r in range(10):
        g=[]
        for c in range(10):
            x=x0+c*w+(w/2 if r%2 else 0); y=y0+r*1.5*s; a,b=w/2,s/2
            t,l,rr=(KIND['org'][0],*KIND['org'][1]) if (r,c) in odd else (BLU,MID,DEEP)
            g+=[poly([(x,y-s),(x+a,y-b),(x,y),(x-a,y-b)],t),poly([(x-a,y-b),(x,y),(x,y+s),(x-a,y+b)],l),poly([(x,y),(x+a,y-b),(x+a,y+b),(x,y+s)],rr)]
        rows.append(f'<g class="arrive" style="--x:0px;--y:{140+r*46}px">'+''.join(g)+'</g>')
    return '\n'.join(rows)

# 3 ---- every tower is full agreement (1.0) tall; orange is the gap still to close
CODES=[('207',.403,'blu','Rare, so each split weighs more','Collect five borderline examples'),('3',.486,'pnk','So broad it catches everything','Say clearly what stays out'),
 ('210',.616,'aub','Easily swapped with code 209','Write one rule to separate them'),('209',.667,'blu','Hard to judge as a second code','Define main and second codes'),('19',.977,'pnk','Clear wording, so we all see it','Copy how it is written')]
CX=lambda i:90+i*354; FULL=396; BASE=738
def codes():
    k=View(0,0,.52).h; g=[]
    for i,(_,a,c,*_r) in enumerate(CODES):
        H=FULL/k; g.append(f'<g class="arrive" style="--x:0px;--y:{90+i*50}px">'+tower(CX(i)+84,BASE-44,84,[(c,H*a,0),('org',H*(1-a),0)])+'</g>')
    return '\n'.join(g)
split_y=lambda a:BASE-FULL*a-44

# 4 ---- three answers in, one gate, two ways out. Band heights are to scale: 939 and 137 of 1,076 items
def settle():
    D=(16,20); g=[]; rect=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for y,face,side in ((404,BLU,'#7f9be0'),(526,OFF,'#d3c2c4'),(648,'#e48df3','#b95ccb')): g.append(solid(rect(-30,y,620,y+100),(0,18),face,side))
    yes=360*939/1076; no=360-yes
    g.append(solid(rect(800,404,1960,404+yes),(0,18),BLU,'#7f9be0'))
    y1=404+yes+14; yc=880
    pts=[(800,y1),(1010,y1),(1010,yc),(1120,yc),(1120,yc+no),(1010-no,yc+no),(1010-no,y1+no),(800,y1+no)]
    g.append(solid(pts,(0,14),ORG,'#c22c08'))
    g.append(solid(rect(560,364,880,798),D,AUB,'#1c030b')); g.append(solid(rect(1100,810,1410,990),D,AUB,'#1c030b'))
    return '\n'.join(g)

# 5 ---- one full-height column per coder; the orange block is the thing to work on
COL=[(BLU,'C1'),(OFF,'C2'),('#f7b5ff','C3')]
def people():
    g=[]
    stacks=[[('aub',78,0),('org',66,1),('blu',84,0)],[('org',78,1),('pnk',66,0),('aub',84,0)],[('blu',78,0),('off',66,0),('org',84,1)]]
    for i,(c,_) in enumerate(COL):
        g.append(poly([(i*640,292),(i*640+640,292),(i*640+640,1080),(i*640,1080)],c))
        g.append(f'<g class="arrive" style="--x:0px;--y:{60+i*50}px">'+tower(i*640+492,580,72,stacks[i],slide=20)+'</g>')
    return '\n'.join(g)
FEED=[(('Strength','Very precise on clear codes such as 19 and 101.'),('Calibrate','Code 3. You read it more strictly than the others.'),('Edge cases','You are careful with borderline items. Help lead the talk on code 207.')),
 (('Strength','Your content codes stay close to the rest of the team.'),('Calibrate','Codes 207 and 3, along with the whole team.'),('Edge cases','Check screening first. It clears 37 of our 39 contradictions.')),
 (('Strength','Screening is almost spotless: one slip in 1,076 items.'),('Calibrate','Codes 209 and 210. Agree what separates them.'),('Edge cases','You add second codes more freely. Set a shared limit with C1.'))]

def deck():
    yield 'title',BLU,AUB,towers(),'Three towers of colored blocks stand side by side. Their blocks match level by level, except one orange block in each tower.',\
      '<h1 style="left:84px;top:64px;font-size:178px">How our<br>answers<br>stack<br>up</h1>'+T('p',94,862,590,'One tower per coder, one block per code. Orange is where one of us saw it differently.')
    yield 'result',AUB,OFF,wall(),'A wall of 100 cubes, one for each percent of items. 73 are blue and 27 are orange.',\
      '<h2 style="left:88px;top:84px;font-size:78px;line-height:1.04">On nearly 3 in 4 items,<br>we all agreed</h2><div class="big" style="left:80px;top:296px">72.8%</div>'\
      +T('p',94,572,620,'Each cube is 1% of our 1,076 items. Blue is where all three of us gave exactly the same codes.')\
      +T('stat',94,820,220,'<b>0.828</b>overall alpha, no screening flag')+T('stat',344,820,210,'<b>0.819</b>with the screening flag')+T('stat',584,820,190,'<b>0.85</b>target in 30&nbsp;days')
    t=''
    for i,(c,a,_,why,fix) in enumerate(CODES):
        t+=T('score',CX(i)+184,round(split_y(a))-36,170,f'{a:.3f}')+T('code',CX(i),784,300,f'Code {c}')+T('note',CX(i),830,290,why)+T('note next',CX(i),926,290,fix)
    yield 'codes',OFF,AUB,codes(),'Five towers of equal height. The colored part is the alpha score: 0.403 for code 207, 0.486 for code 3, 0.616 for code 210, 0.667 for code 209 and 0.977 for code 19. The orange part is the gap to full agreement.',\
      '<h2 style="left:88px;top:70px;font-size:96px">Four codes we read differently</h2>'+T('p',1420,137,410,'Orange is the gap to full agreement','text-align:right;white-space:nowrap;left:1330px;width:500px')+t
    yield 'settle','#f7b5ff',AUB,settle(),'Flow diagram. Three answers reach a check: do two match? 939 items pass straight through and 137 go to a review panel.',\
      '<h2 style="left:88px;top:70px;font-size:120px;line-height:1">Two agree, it’s in.<br>If not, we talk.</h2>'+''.join(T('lane',94,y,400,n,f'color:{c}') for n,y,c in (('C1',427,AUB),('C2',549,AUB),('C3',671,AUB)))\
      +T('gate',596,488,270,'Do at least two match?')+T('out',940,434,860,'<b>Yes, 939 items</b>The shared answer goes straight in.')+T('gate',1134,844,260,'Review panel','font-size:52px')\
      +T('out sm',1464,800,390,'<b>No, 137 items</b>Meets weekly, picks one answer and adds the rule to our guide.')
    t=''
    for i,(_,n) in enumerate(COL):
        t+=f'<div class="who" style="left:{i*640+(88 if i==0 else 56)}px;top:330px">{n}</div>'
        t+=''.join(T('note',i*640+(94 if i==0 else 60),y,470,f'<b>{h}</b>{x}') for y,(h,x) in zip((640,772,904),FEED[i]))
    yield 'people',AUB,OFF,people(),'Three columns, one per coder, each with a strength, a calibration point and an edge case.',\
      '<h2 style="left:88px;top:86px;font-size:112px">What each of us takes away</h2>'+t.replace('class="who"','class="who" ')
V2=CSS+'''  .p,.note,.stat,.out { text-wrap:balance; }
  .big { font:380 246px/1 "Source Serif 4",serif; letter-spacing:-.05em; }
  .stat { font-size:26px; line-height:1.3; } .stat b { display:block; font:400 70px/1.15 "Source Serif 4",serif; letter-spacing:-.03em; }
  .score { font:400 64px/1.1 "Source Serif 4",serif; letter-spacing:-.03em; }
  .code { font-size:32px; font-weight:650; } .note { font-size:26px; line-height:1.32; } .note b { display:block; font-weight:650; }
  .next { padding-top:14px; border-top:2px solid currentColor; }
  .lane { font:400 46px/1.1 "Source Serif 4",serif; } .gate { font:380 58px/1.02 "Source Serif 4",serif; letter-spacing:-.03em; color:#faf5f2; }
  .out { font-size:32px; line-height:1.35; } .out b { display:block; font:380 108px/1.15 "Source Serif 4",serif; letter-spacing:-.04em; } .out.sm { font-size:28px; } .out.sm b { font-size:56px; }
  .who { font:360 170px/1 "Source Serif 4",serif; letter-spacing:-.05em; color:#340716; } #people .note { color:#340716; }
'''
if __name__=='__main__': build(deck,css=V2,title_text='How our answers stack up')
