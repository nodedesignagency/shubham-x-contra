N,M=11,3
# 33 slots, 24 pass = 72.7%
STOPS={(2,0):0,(8,1):0,(5,2):0,(5,0):1,(0,1):1,(9,2):1,(9,0):2,(3,1):2,(1,2):2}
def scene(P):
    cu,cv=P['cu'],P['cv'];ux,uy=P['u'];vx,vy=P['v'];X0,Y0=P['o'];gap=P['gap'];th=P['th'];I=P['ink']
    hu,hv=P['hu']/cu,P['hv']/cv; ru,rv=P['ru']/cu,P['rv']/cv
    pu,pv=P['pu'],P['pv']
    pt=lambda u,v,z:(X0+u*cu*ux+v*cv*vx, Y0+u*cu*uy+v*cv*vy+z)
    S=lambda ps:' '.join(f'{x:.1f},{y:.1f}' for x,y in ps)
    poly=lambda ps,f,sw=1.5,st=I,e='':f'<polygon points="{S(ps)}" fill="{f}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round" {e}/>'
    a,b,c,d=-pu-P['lead'],N-1+pu,-pv,M-1+pv
    ku,kv=P['cut']/cu,P['cut']/cv
    cells=[(u,v) for u in range(N) for v in range(M)]
    def card(k):
        z=k*gap; col,e1,e2,e3=P['cards'][k]; g=[f'<g id="card-{k+1}">']
        edge=[(a,c),(b-ku,c),(b,c+kv),(b,d)]
        for (p,q),f in zip(zip(edge,edge[1:]),(e1,e2,e3)):
            g.append(poly([pt(*p,z),pt(*q,z),pt(*q,z+th),pt(*p,z+th)],f))
        for i in range(1,P['layers']):
            g.append(f'<polyline points="{S([pt(*p,z+th*i/P["layers"]) for p in edge])}" fill="none" stroke="{I}" stroke-width="1"/>')
        g.append(poly([pt(*p,z) for p in edge]+[pt(a,d,z)],col))
        for r in range(M-1):
            p,q=pt(-.42,r+.5,z),pt(N-1+.42,r+.5,z)
            g.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{I}" stroke-width="1.2" stroke-dasharray="2 7" stroke-linecap="round"/>')
        for u,v in cells:
            sq=[pt(u-hu,v-hv,z),pt(u+hu,v-hv,z),pt(u+hu,v+hv,z),pt(u-hu,v+hv,z)]
            st=STOPS.get((u,v),9)
            if st==k: g.append(poly(sq,P['stop'][0]))
            elif st<k: g.append(poly(sq,I,1.2))      # nothing arrives: dark slot
            else: g.append(poly(sq,P['beam'][0]))
        lx,ly=pt(a+.34,-.33,z)
        g.append(f'<text transform="matrix({ux} {uy} {-vx} {-vy} {lx:.1f} {ly:.1f})" font-size="80" font-weight="480" letter-spacing="-4" fill="{I}">C{k+1}</text>')
        g.append('</g>'); return '\n'.join(g)
    def beams(k):
        z0=(k-1)*gap; z1=k*gap if k<3 else P['bottom']; g=[f'<g id="light-{k}">']
        for u,v in sorted(cells,key=lambda q:(-q[1],q[0])):
            st=STOPS.get((u,v),9)
            if st<k: continue
            L,R=P['stop'] if st<9 else P['beam']
            A,B,D=(u-ru,v-rv),(u+ru,v-rv),(u+ru,v+rv)
            g.append(poly([pt(*A,z0),pt(*B,z0),pt(*B,z1),pt(*A,z1)],L,1.2))
            g.append(poly([pt(*B,z0),pt(*D,z0),pt(*D,z1),pt(*B,z1)],R,1.2))
        g.append('</g>'); return '\n'.join(g)
    out=[beams(3)]
    for k in (2,1): out+= [card(k),beams(k)]
    out.append(card(0))
    return '\n'.join(out),pt
base=dict(lead=1.62,cu=70,cv=118,u=(.80,.36),v=(.74,-.42),o=(1060,226),gap=252,th=22,layers=4,hu=12,hv=35,ru=4,rv=9,pu=.75,pv=.6,cut=58,bottom=1500)
Y=('#ffe02e','#d6b300');O=('#ff5b22','#c73d0a')
W=('#efeee6','#cfcdc2','#f8f7f1','#b3b1a6');V=('#b99bff','#9676e6','#d3c0ff','#7b5bcb');G=('#58b947','#3f9330','#86d477','#2f7523');B=('#4b93ff','#2f73dc','#86b6ff','#2058b0')
VARS={
'a':dict(base,bg='#151a18',ink='#151a18',fg='#f2f1eb',mut='#7d8580',cards=[V,W,G],beam=Y,stop=O),
'b':dict(base,bg='#151a18',ink='#151a18',fg='#f2f1eb',mut='#7d8580',cards=[W,W,W],beam=Y,stop=O),
'c':dict(base,bg='#efeee8',ink='#151a18',fg='#151a18',mut='#8f918b',cards=[V,B,G],beam=Y,stop=O),
'd':dict(base,bg='#b99bff',ink='#17131f',fg='#17131f',mut='#6c50a8',cards=[W,W,W],beam=Y,stop=O),
}
if __name__=='__main__':
    for n,P in VARS.items():
        svg,_=scene(P)
        open(f'v_{n}.html','w').write(f'''<!DOCTYPE html><meta charset=utf-8><style>@font-face{{font-family:Mona;src:url(mona.woff2);font-weight:200 900;font-stretch:75% 125%}}body{{margin:0;background:{P['bg']};color:{P['fg']};font-family:Mona}}svg{{position:absolute;inset:0}}h1{{position:absolute;left:90px;top:80px;margin:0;font-size:116px;line-height:1.02;letter-spacing:-.045em;font-weight:360}}i{{font-style:normal;color:{P['mut']}}}p{{position:absolute;left:94px;bottom:86px;font-size:30px;line-height:1.35;margin:0;width:480px}}</style><svg width=1920 height=1080>{svg}</svg><h1>Where our<br>coding lines up<br><i>and where it<br>doesn't yet</i></h1><p>One card per coder. Light reaches the bottom only where all three match: 72.8% of items.</p>''')
