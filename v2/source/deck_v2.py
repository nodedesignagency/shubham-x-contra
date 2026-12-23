"""Deck v2, "How our answers stack up". Run: python3 deck_v2.py  ->  ../inter-coder-agreement-deck-v2.html"""
from v2 import *
from titles import solid, rounded
from towers import towers, KIND, TITLE, SLIP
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
    yield 'title',BLU,AUB,towers(),'Three towers of colored blocks, one per coder. In three rows, two towers show the same code and an orange block with a different code slips out of the third.',TITLE
    yield 'result',AUB,OFF,wall(),'100 cubes, one for each percent of items. 73 are blue and 27 are orange.',\
      '<div class="big" style="left:72px;top:36px">72.8<span style="margin-left:.035em">%</span></div><h2 class="claim" style="left:1130px;top:100px;width:700px">of items got the same codes from all three of us</h2>'\
      +T('stat',1130,298,300,'<b>0.828</b>overall alpha')+T('stat',1450,298,380,'<b>0.819</b>with the screening flag')+T('quiet',94,438,600,'Each cube is 1% of our 1,076 items')
    t=''.join(T('score',CX(i),text_y(a),330,f'<strong>Code {c}</strong><b>{a:.3f}</b>{why}') for i,(c,a,why) in enumerate(CODES))
    yield 'codes',OFF,AUB,codes(),'Five towers whose height is the alpha score. Four are orange: code 207 at 0.403, code 3 at 0.486, code 210 at 0.616 and code 209 at 0.667. Code 19 is blue, at 0.977.',\
      '<h2 style="left:88px;top:74px;font-size:116px;line-height:1.02">Four codes we<br>read differently</h2>'+T('p',94,342,600,'Alpha for each code. 1 is full agreement.')+t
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
V2=CSS+SLIP+'''  .p,.note,.stat,.out { text-wrap:balance; }
  .big { font:360 430px/1 "Source Serif 4",serif; letter-spacing:-.055em; }
  .claim { font-size:62px; line-height:1.08; letter-spacing:-.03em; } .quiet { font-size:26px; line-height:1.3; color:#cdb6bd; }
  .stat { font-size:26px; line-height:1.3; } .stat b { display:block; font:400 70px/1.15 "Source Serif 4",serif; letter-spacing:-.03em; }
  .score { font-size:28px; line-height:1.3; } .score strong { display:block; font-weight:650; font-size:30px; } .score b { display:block; font:380 96px/1.1 "Source Serif 4",serif; letter-spacing:-.04em; }
  .note { font-size:26px; line-height:1.32; } .note b { display:block; font-weight:650; }
  .lane { font:400 46px/1.1 "Source Serif 4",serif; } .gate { font:380 58px/1.02 "Source Serif 4",serif; letter-spacing:-.03em; color:#faf5f2; }
  .out { font-size:32px; line-height:1.35; } .out b { display:block; font:380 108px/1.15 "Source Serif 4",serif; letter-spacing:-.04em; } .out.sm { font-size:28px; } .out.sm b { font-size:56px; }
  .who { font:360 170px/1 "Source Serif 4",serif; letter-spacing:-.05em; color:#340716; } #people .note { color:#340716; }
'''
if __name__=='__main__': build(deck,css=V2,title_text='How our answers stack up')
