"""Slide 5 without cards: four options to compare. Run: python3 people_options.py  ->  ../options/slide5-options.html"""
from deck_v2 import *
K=View(0,0,.52).h; PINK='#f7b5ff'
cube=lambda x,y,R,kind,h: tower(x,y,R,[(kind,h/K,0)])
rule=lambda x0,x1,y,c=AUB: f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{c}" stroke-width="2"/>'
dots=lambda x0,x1,y,c: f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{c}" stroke-width="3" stroke-dasharray="3 8"/>'
H='<h2 style="left:86px;top:74px;font-size:116px;line-height:1.02">What each of us takes away</h2>'

def rows():
    g=[cube(546,292,26,'blu',34),cube(1206,292,26,'org',34)]+[rule(90,1830,y) for y in (346,576,806)]
    t=T('head',592,256,300,'Strength')+T('head',1252,256,300,'Next step')
    for i,(n,up,nx) in enumerate(FEED):
        y=348+i*230; t+=T('cell',86,y,360,n,'font-size:150px;letter-spacing:-.05em;font-weight:360')+T('cell',520,y,650,up,'white-space:nowrap;font-size:47px')+T('cell',1180,y,650,nx,'white-space:nowrap;font-size:47px')
    yield 'rows',OFF,AUB,''.join(g),'A table with one open row per coder: strength in the middle, next step on the right.',H+t
def single():
    n,up,nx=FEED[1]; x=1130
    g=tower(x,1140,150,[('org',400/K,1),('blu',440/K,0)],slide=44)
    yield 'single',PINK,AUB,g,'One coder per slide: a huge C2, one tower, one strength and one next step.',\
      T('cell',62,40,900,n,'height:auto;display:block;font-size:660px;line-height:1;letter-spacing:-.07em;font-weight:340')+T('p',94,906,700,'What C2 takes away')\
      +T('point',1350,400,480,f'<small>Strength</small>{up}','font-size:62px')+T('point',1350,800,480,f'<small>Next step</small>{nx}','font-size:62px')
def halves():
    g=[poly([(960,0),(1920,0),(1920,1080),(960,1080)],ORG)]; t=''
    for x,head,k in ((92,'What we<br>do well',1),(1052,'What<br>comes next',2)):
        t+=f'<h2 style="left:{x-4}px;top:74px;font-size:124px;line-height:1.02">{head}</h2>'
        for i,f_ in enumerate(FEED):
            y=430+i*180; g.append(rule(x,x+776,y)); t+=T('cell',x,y+4,120,f_[0],'height:176px;font-size:46px')+T('cell',x+120,y+4,660,f_[k],'height:176px;font-size:46px;white-space:nowrap')
    yield 'halves',BLU,AUB,''.join(g),'Two halves: strengths on blue, next steps on orange, with all three coders listed in each.',t
def spine():
    x,R,h=960,150,240; V=View(x,1070,.52); g=[tower(x,1170,R,[('off',(h+100)/K,0),('pnk',h/K,0),('blu',h/K,0)])]; t=T('head',290,318,400,'Strength','text-align:right')+T('head',1230,318,400,'Next step')
    for i,(n,up,nx) in enumerate(FEED):
        y=470+i*h; g.append(on_wall(V,0,R,R,0,(2.5-i)*h/K,104,n,AUB)); g+=[dots(712,800,y,OFF),dots(1120,1208,y,OFF)]
        t+=T('cell',90,y-115,600,up,'justify-content:flex-end;white-space:nowrap;font-size:44px')+T('cell',1230,y-115,600,nx,'white-space:nowrap;font-size:44px')
    yield 'spine',AUB,OFF,''.join(g),'One tower with a block per coder. Strengths sit on the left and next steps on the right.',H+t
def options():
    for f_ in (rows,single,halves,spine): yield from f_()
CSS5=V2+'''  .cell { height:230px; display:flex; align-items:center; font:400 50px/1.12 "Source Serif 4",serif; letter-spacing:-.02em; text-wrap:balance; } .head { font-size:30px; line-height:1.35; }
'''
if __name__=='__main__': build(options,'options/slide5-options.html',CSS5,'Slide 5 options')
