"""Title option for v2: three towers, one per coder, for the same item. Run: python3 towers.py
Each block is one code. Matching blocks sit at the same height; an orange block slips out where one coder gave a different code."""
from v2 import *
#            face up, (wall facing left, wall facing right)
KIND={'aub':('#5e1a37',('#340716','#4a1028')),'pnk':('#f9c4ff',('#d67be6','#f49bff')),'off':('#ffffff',('#ddd0d0','#faf5f2')),'blu':('#8aa6f5',('#3f63d6','#5b7eea')),'org':('#ff8a63',('#d23409',ORG))}
LEVELS=[('blu',90),('pnk',150),('aub',90),('blu',176),('off',90),('pnk',176),('off',80),('aub',176),('pnk',110)]   # bottom to top
#   level: (code two of us gave, code the third gave, which tower slips out, and which way: -1 left, 1 right)
SPLIT={7:('207','3',0,-1),5:('209','210',2,1),3:('3','207',1,-1)}   # one each, so no coder is singled out
def on_wall(V,x0,y0,x1,y1,z,size,t,fill):
    """Text lying flat on the wall that runs from (x0,y0) to (x1,y1), centred at height z."""
    p,q=V(x0,y0,z),V(x1,y1,z); k=(q[1]-p[1])/(q[0]-p[0])
    return f'<text class="se" transform="matrix(1 {k:.4f} 0 1 {f((p[0]+q[0])/2)} {f((p[1]+q[1])/2+size*.33)})" text-anchor="middle" font-size="{size}" font-weight="420" letter-spacing="{f(-size*.03)}" fill="{fill}">{t}</text>'
def towers(cx=(1050,1368,1686),base=1160,R=120,slip=90):
    g=[]
    for t,x in enumerate(cx):
        V=View(x,base,.52); z=0; tower=[]
        for i,(kind,h) in enumerate(LEVELS):
            two,one,who,way=SPLIT.get(i,(None,None,None,0)); odd=who==t
            d=slip*.72 if odd else 0; ox,oy=way*d,d
            foot=[(ox-R,oy),(ox,oy+R),(ox+R,oy),(ox,oy-R)]
            top,sides=KIND['org' if odd else kind]; part=''.join(block(V,foot,z,z+h,top,sides))
            if two: part+=on_wall(V,ox,oy+R,ox+R,oy,z+h/2,74,one if odd else two,AUB if odd or kind!='aub' else OFF)
            tower.append(f'<g class="slip" style="--x:{-ox:.0f}px;--y:{-oy*V.t:.0f}px">{part}</g>' if odd else part); z+=h
        g.append(f'<g class="arrive" style="--x:0px;--y:{420+t*160}px">'+''.join(tower)+'</g>')
    # key: a small orange block beside its label
    K=View(121,961,.52); q=27; g+=block(K,[(-q,0),(0,q),(q,0),(0,-q)],0,34,KIND['org'][0],KIND['org'][1])
    return '\n'.join(g)
TITLE='<h1 style="left:86px;top:74px;font-size:124px;line-height:1.02;white-space:nowrap">How our answers<br>stack up</h1>'+T('p',94,806,620,'We all coded the same item.<br>Each tower is one coder’s answer.')+T('p',172,928,520,'One of us gave a different code')
SLIP='''  .se { font-family:"Source Serif 4",serif; font-optical-sizing:auto; }
  @media (prefers-reduced-motion:no-preference) { .play .slip { animation:arrive 1s cubic-bezier(.3,1.35,.5,1) 1.15s both; } }
'''
def options():
    yield 'towers',BLU,AUB,towers(),'Three towers of colored blocks, one per coder. In three rows, two towers show the same code and an orange block with a different code slips out of the third.',TITLE
if __name__=='__main__': build(options,'options/title-towers.html',CSS+SLIP)
