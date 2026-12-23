"""Two title options for v2: tags and speech bubbles. Run: python3 titles.py"""
from v2 import *
BLUE_S,ORG_S,PNK_S,AUB_S='#7f9be0','#c22c08','#b95ccb','#1c030b'
def rounded(pts,r):
    """Sample a polygon with rounded corners. r is one radius or one per corner."""
    n=len(pts); r=r if isinstance(r,(list,tuple)) else [r]*n; out=[]
    for i,(x,y) in enumerate(pts):
        (ax,ay),(bx,by)=pts[i-1],pts[(i+1)%n]
        la,lb=math.hypot(ax-x,ay-y),math.hypot(bx-x,by-y); u=((ax-x)/la,(ay-y)/la); v=((bx-x)/lb,(by-y)/lb)
        th=math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1]))); t=min(r[i]/math.tan(th/2),la/2,lb/2); k=1-.5523*min(1,(math.pi-th)/(math.pi/2)) if th>math.pi/2 else .4477
        p=[(x+u[0]*t,y+u[1]*t),(x+u[0]*t*k,y+u[1]*t*k),(x+v[0]*t*k,y+v[1]*t*k),(x+v[0]*t,y+v[1]*t)]
        for j in range(15):
            s=j/14; w=((1-s)**3,3*s*(1-s)**2,3*s*s*(1-s),s**3); out.append((sum(a*q[0] for a,q in zip(w,p)),sum(a*q[1] for a,q in zip(w,p))))
    return out
def path(ps): return 'M'+'L'.join(f'{f(x)} {f(y)}' for x,y in ps)+'Z'
def solid(ps,d,face,side,hole=None):
    """A flat face with solid thickness: one shape for the side, one for the face."""
    dx,dy=d; parts=[]
    for (ax,ay),(bx,by) in zip(ps,ps[1:]+ps[:1]):
        q=[(ax,ay),(bx,by),(bx+dx,by+dy),(ax+dx,ay+dy)]; ar=sum(q[i-1][0]*q[i][1]-q[i][0]*q[i-1][1] for i in range(4))
        if abs(ar)>.01: parts.append(path(q if ar>0 else q[::-1]))
    face_d=path(ps)+(path(hole) if hole else '')
    return f'<path d="{"".join(parts)}" fill="{side}" stroke="{side}" stroke-width=".9"/><path d="{face_d}" fill="{face}" stroke="{face}" stroke-width="1.2" fill-rule="evenodd"/>'
def label(x,y,size,t,fill,rot=0,small=None):
    s=f'<g transform="translate({f(x)} {f(y)}) rotate({rot})" text-anchor="middle" fill="{fill}">'
    if small: s+=f'<text y="{f(-size*.80)}" class="sa" font-size="34" font-weight="500">{small}</text>'
    return s+f'<text class="se" font-size="{size}" font-weight="380" letter-spacing="{f(-size*.04)}">{t}</text></g>'

def tags():
    g=[]; D=(16,20)
    # the item: one solid bar the three tags hang from
    g.append(poly([(806,0),(1826,0),(1826,150),(806,150)],AUB)); g.append(poly([(806,150),(1826,150),(1852,182),(832,182)],AUB_S)); g.append(poly([(1826,0),(1852,0),(1852,182),(1826,150)],AUB_S))
    g.append(f'<text x="1316" y="102" text-anchor="middle" class="se" font-size="68" font-weight="380" letter-spacing="-2" fill="{OFF}">The same item</text>')
    for hx,hy,ax,rot,t,face,side in ((978,322,978,3.5,'207',BLU,BLUE_S),(1316,404,1316,-1.5,'207',BLU,BLUE_S),(1654,346,1654,-4,'3',PNK,PNK_S)):
        W,H=326,600; c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); R=lambda x,y:(hx+c*x-s*y,hy+s*x+c*y)
        body=[R(*p) for p in rounded([(-W/2+84,-66),(W/2-84,-66),(W/2,40),(W/2,H-66),(-W/2,H-66),(-W/2,40)],26)]
        hole=[R(25*math.cos(i*math.pi/20),25*math.sin(i*math.pi/20)) for i in range(40)]
        g.append('<g class="drop">'+f'<path d="M{ax-17} 166L{f(hx)} {f(hy)}M{ax+17} 166L{f(hx)} {f(hy)}" stroke="{AUB}" stroke-width="8" fill="none"/>'+solid(body,D,face,side,hole)
          +f'<path d="M{ax-17} 166L{f(hx)} {f(hy)}L{ax+17} 166" stroke="{AUB}" stroke-width="8" fill="none" stroke-linejoin="round"/>'+label(*R(0,352),214,t,AUB,rot,'Code')+'</g>')
    return '\n'.join(g)

def bubbles():
    D=(18,22); g=[]
    circ=lambda cx,cy,r,a0,a1:[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/120)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/120))) for i in range(121)]
    one=circ(1060,322,262,118,118+322)+[(838,640)]
    two=rounded([(1390,84),(1850,84),(1850,540),(1640,540),(1476,662),(1510,540),(1390,540)],[84,84,84,10,12,10,84])
    three=rounded([(1060,696),(1760,696),(1760,984),(1604,984),(1650,1058),(1470,984),(1060,984)],[144,144,144,3,8,10,144])
    for ps,x,y,t,face,side,ink in ((one,1060,412,'207',ORG,ORG_S,AUB),(two,1620,398,'207',ORG,ORG_S,AUB),(three,1410,918,'3',AUB,AUB_S,OFF)):
        g.append('<g class="drop">'+solid(ps,D,face,side)+label(x,y,232 if t!='3' else 214,t,ink,0,'Code')+'</g>')
    return '\n'.join(g)

def options():
    yield 'tags',ORG,AUB,tags(),'Three large tags hang from the same item. Two say code 207 and one says code 3.',\
      '<h1 style="left:84px;top:64px;font-size:178px">One<br>item,<br>three<br>labels</h1>'+T('p',94,862,540,'Three coders tag every item. Most of the time, all three tags match.')
    yield 'bubbles',BLU,AUB,bubbles(),'Three large speech bubbles. Two say code 207 and one says code 3.',\
      '<h1 style="left:84px;top:64px;font-size:178px">Are we<br>saying<br>the same<br>thing?</h1>'+T('p',94,862,540,'Three coders read every item. Most of the time, we all give the same answer.')
OPT=CSS+'''  .se { font-family:"Source Serif 4",serif; font-optical-sizing:auto; } .sa { font-family:"Instrument Sans",sans-serif; }
  @media (prefers-reduced-motion:no-preference) { .play .drop { animation:drop .9s cubic-bezier(.16,1,.3,1) both; } .play .drop:nth-of-type(2) { animation-delay:.14s; } .play .drop:nth-of-type(3) { animation-delay:.28s; } @keyframes drop { from { transform:translateY(-70px); opacity:0; } } }
'''
if __name__=='__main__': build(options,'options/title-options.html',OPT)
