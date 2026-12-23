"""Title option for v2: three towers, one per coder, for the same item. Run: python3 towers.py
Each block is one code. Matching blocks sit at the same height in every tower; orange marks a code only one coder gave."""
from v2 import *
#            face up, (wall facing left, wall facing right)
KIND={'aub':('#5e1a37',('#340716','#4a1028')),'pnk':('#f9c4ff',('#d67be6','#f49bff')),'off':('#ffffff',('#ddd0d0','#faf5f2')),'blu':('#8aa6f5',('#3f63d6','#5b7eea')),'org':('#ff8a63',('#d23409',ORG))}
LEVELS=[('blu',120),('pnk',210),('aub',130),('off',180),('blu',110),('pnk',150),('aub',240),('off',120),('pnk',160)]   # bottom to top
ODD={(0,6):1,(2,3):1,(1,4):1}      # (tower, level): one each, so no coder is singled out
def towers(cx=(972,1326,1680),base=1262,R=148):
    g=[]
    for t,x in enumerate(cx):
        V=View(x,base,.52); z=-120; tower=[]
        for i,(kind,h) in enumerate(LEVELS):
            odd=(t,i) in ODD; s=46 if odd else 0          # the odd block slides toward us
            foot=[(-R-s*.72,s*.72),(-s*.72,R+s*.72),(R-s*.72,s*.72),(-s*.72,-R+s*.72)]
            top,sides=KIND['org' if odd else kind]; tower+=block(V,foot,z,z+h,top,sides); z+=h
        g.append(f'<g class="arrive" style="--x:0px;--y:{420+t*160}px">'+''.join(tower)+'</g>')
    return '\n'.join(g)
def options():
    yield 'towers',BLU,AUB,towers(),'Three towers of colored blocks stand side by side. Their blocks match level by level, except one orange block in each tower.',\
      '<h1 style="left:84px;top:64px;font-size:178px">How our<br>answers<br>stack<br>up</h1>'+T('p',94,862,590,'One tower per coder, one block per code. Orange is where one of us saw it differently.')
if __name__=='__main__': build(options,'options/title-towers.html')
