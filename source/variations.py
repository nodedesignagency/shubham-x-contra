"""Draws four title slide variations as plain SVG shapes. Run: python3 variations.py"""
import base64, math, os
HERE=os.path.dirname(os.path.abspath(__file__))
f=lambda v:f'{v:.1f}'
S=lambda ps:' '.join(f'{f(x)},{f(y)}' for x,y in ps)
def poly(ps,fill,st='none',sw=0,e=''):
    return f'<polygon points="{S(ps)}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"' if sw else '')+f' {e}/>'
def line(p,q,c,w,e=''): return f'<line x1="{f(p[0])}" y1="{f(p[1])}" x2="{f(q[0])}" y2="{f(q[1])}" stroke="{c}" stroke-width="{w}" {e}/>'
def circ(x,y,r,fill,st=None,sw=0): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+'/>'

# ---------- A. Tracks: three coders run side by side, one takes a detour and rejoins
def offset_path(pts,radii,d):
    """Parallel path at distance d from a polyline with rounded corners."""
    dirs=[];n=len(pts)
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        L=math.hypot(x1-x0,y1-y0); dirs.append(((x1-x0)/L,(y1-y0)/L))
    nor=[(-dy,dx) for dx,dy in dirs]
    q=[(pts[0][0]+nor[0][0]*d,pts[0][1]+nor[0][1]*d)]
    for i in range(1,n-1):
        a,b=nor[i-1],nor[i]; k=1+a[0]*b[0]+a[1]*b[1]
        q.append((pts[i][0]+(a[0]+b[0])*d/k,pts[i][1]+(a[1]+b[1])*d/k))
    q.append((pts[-1][0]+nor[-1][0]*d,pts[-1][1]+nor[-1][1]*d))
    out=f'M{f(q[0][0])} {f(q[0][1])}'
    for i in range(1,n-1):
        u,v=dirs[i-1],dirs[i]; cr=u[0]*v[1]-u[1]*v[0]; s=1 if cr>0 else -1
        r=radii[i-1]-s*d; ang=math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1]))); t=r*math.tan(ang/2)
        out+=f' L{f(q[i][0]-u[0]*t)} {f(q[i][1]-u[1]*t)} A{f(r)} {f(r)} 0 0 {1 if s>0 else 0} {f(q[i][0]+v[0]*t)} {f(q[i][1]+v[1]*t)}'
    return out+f' L{f(q[-1][0])} {f(q[-1][1])}'
def tracks():
    bg,ink='#2a2247','#2a2247'; w=112
    g=[]
    for y in range(36,1080,54):
        for x in range(30,1920,54): g.append(circ(x,y,7,'#322a54'))
    xa,xb,ya,out=1010,1500,372,140
    main=[(xa,-80),(xa,ya),(xb,ya),(xb,1160)]; R=[200,200]
    st=lambda d,c,sw,e='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" {e}/>'
    Y,P,O='#ffd52e','#ff6bf5','#ff6a24'
    # C1 and C3 drift away from the bundle on the last straight, then rejoin
    def drift(side):
        x0,y0,x1=xa+side*w,ya-side*w,xb+side*w; x2=x1+side*out
        pts=[(x0,-80),(x0,y0),(x1,y0),(x1,640),(x2,640+out),(x2,890),(x1,890+out),(x1,1200)]
        return pts,[R[0]-side*w,R[1]+side*w,100,100,100,100]
    p1,r1=drift(-1); p3,r3=drift(1)
    g.append(st(offset_path(p3,r3,0),O,w)); g.append(st(offset_path(p3,r3,20),'#fff',7))
    g.append(st(offset_path(p3,r3,-20),'#ffa267',9,'stroke-dasharray="16 15"'))
    g.append(st(offset_path(main,R,0),P,w)); g.append(st(offset_path(main,R,0),'#fff',7))
    g.append(st(offset_path(p1,r1,0),Y,w))
    for d in (-19,19): g.append(st(offset_path(p1,r1,d),ink,7))
    # shared stops, and the points where C1 and C3 are furthest apart
    g.append(f'<rect x="{xb-w-26}" y="574" width="{2*w+52}" height="52" rx="26" fill="#fff" stroke="{ink}" stroke-width="7"/>')
    for x in (xb-w-out,xb+w+out): g.append(circ(x,835,25,'#fff',ink,7))
    for x,y,t,c in ((1010-w,120,'C1','#4f86ff'),(1010,120,'C2','#3df0ae'),(1010+w,120,'C3','#b79cff')):
        g.append(circ(x,y,46,c)); g.append(f'<text x="{x}" y="{y+13}" text-anchor="middle" font-size="36" font-weight="560" letter-spacing="-1" fill="{ink}">{t}</text>')
    return bg,'\n'.join(g)

# ---------- B. Panels: the same dot pattern, read three times, standing on a grid floor
def panels():
    bg,ink='#dce8df','#15181b'; F,CX,CY,H=1500,1080,470,2.35
    pr=lambda x,y,z:(CX+F*x/z,CY-F*(y-H)/z)
    g=[]
    for i in range(-16,17):
        x=i*1.6; g.append(line(pr(x,0,3.2),pr(x,0,60),ink,1.6))
    z=4.2
    while z<40: g.append(line(pr(-40,0,z),pr(40,0,z),ink,1.6)); z*=1.23
    NX,NY=10,15
    def size(i,j):
        a=i/(NX-1);b=j/(NY-1)
        return .16+.84*abs(math.sin(3.1*(a*.9+b*1.15)+.35))**1.5
    def panel(x,z,W,Ht,th,col,odd,name):
        c,s=math.cos(th),math.sin(th); y0=.0
        P=lambda u,v:pr(x+u*c,y0+v,z+u*s)
        g.append(poly([P(0,0),P(W,0),P(W,Ht),P(0,Ht)],col,ink,2))
        m=.34; sx=(W-2*m)/(NX-1); sy=(Ht-2*m-.42)/(NY-1); k=.5523
        for j in range(NY):
            for i in range(NX):
                r=.47*min(sx,sy)*size(i,j); fill=ink
                if (i,j) in odd: r=.47*min(sx,sy)*(1.0 if size(i,j)<.55 else .5); fill='#ffffff'
                u,v=m+i*sx,m+j*sy
                q=[(1,0),(1,k),(k,1),(0,1),(-k,1),(-1,k),(-1,0),(-1,-k),(-k,-1),(0,-1),(k,-1),(1,-k),(1,0)]
                p=[P(u+a*r,v+b*r) for a,b in q]
                d=f'M{f(p[0][0])} {f(p[0][1])}'
                for n in range(1,13,3): d+=' C'+' '.join(f'{f(a)} {f(b)}' for a,b in p[n:n+3])
                g.append(f'<path d="{d}Z" fill="{fill}"/>')
        a=P(W-m-.42,Ht-.42); b=P(W-m+.14,Ht-.42); sc=math.hypot(b[0]-a[0],b[1]-a[1])/.56
        g.append(f'<text transform="matrix(1 {(b[1]-a[1])/(b[0]-a[0]):.4f} 0 1 {f(a[0])} {f(a[1])})" font-size="{f(.3*sc)}" font-weight="520" letter-spacing="-1" fill="{ink}">{name}</text>')
        for (u,v),(du,dv) in (((W/2,Ht),(0,1)),((W/2,0),(0,1)),((0,Ht/2),(1,0)),((W,Ht/2),(1,0))):
            g.append(line(P(u-du*.16,v-dv*.16),P(u+du*.16,v+dv*.16),ink,3))
    panel(3.52,10.3,2.3,3.55,.22,'#ffc81f',{(8,9),(7,3),(9,12)},'C3')
    panel(1.58,7.9,2.35,3.55,.22,'#2f62f0',{(8,9),(5,3),(6,12)},'C2')
    panel(-.62,6.0,2.4,3.6,.22,'#ff5b2b',{(2,11),(7,3),(4,7)},'C1')
    return bg,'\n'.join(g)

# ---------- C. Field: one dash per item, 1,076 in total
def field():
    bg,ink='#ffd91f','#17151c'; cx,cy,R0=1640,1810,1530; step,thick=27,17
    rows=[]
    r=R0
    while cy-r<1080+step:
        # visible angle range (angle measured from straight up)
        lo=max(-1,min(1,(-6-cx)/r)); hi=min(1,(1926-cx)/r); a0,a1=math.asin(lo),math.asin(hi)
        yb=(cy-1086)/r
        if yb<1:
            am=math.acos(yb); a0,a1=max(a0,-am),min(a1,am)
            if a1-a0>.03: rows.append((r,a0,a1))
        r-=step
    tot=sum((b-a)*r for r,a,b in rows); L=tot/1076
    raw=[(b-a)*r/L for r,a,b in rows]; n=[max(1,int(v)) for v in raw]
    for i in sorted(range(len(raw)),key=lambda i:-(raw[i]-int(raw[i])))[:1076-sum(n)]: n[i]+=1
    assert sum(n)==1076
    cells=[]
    for k,((r,a,b),m) in enumerate(zip(rows,n)):
        for i in range(m):
            t=(a+(i+.5)/m*(b-a)); x=cx+r*math.sin(t); y=cy-r*math.cos(t)
            mid=1330+150*math.sin(y/125)+60*math.sin(y/47+1)
            h=math.sin(k*12.9898+i*78.233)*43758.5453; h-=math.floor(h)
            cells.append((abs(x-mid)*(.62+.76*h),k,i))
    order={(k,i):p for p,(_,k,i) in enumerate(sorted(cells))}
    g=[]; cnt=[0,0,0]
    for k,((r,a,b),m) in enumerate(zip(rows,n)):
        gap=9/r
        for i in range(m):
            t0=a+i/m*(b-a)+gap/2; t1=a+(i+1)/m*(b-a)-gap/2
            p=order[(k,i)]; c=0 if p<137 else 1 if p<293 else 2; cnt[c]+=1
            ro,ri=r+thick/2,r-thick/2; q=lambda R,t:f'{f(cx+R*math.sin(t))} {f(cy-R*math.cos(t))}'
            g.append(f'<path d="M{q(ro,t0)}A{f(ro)} {f(ro)} 0 0 1 {q(ro,t1)}L{q(ri,t1)}A{f(ri)} {f(ri)} 0 0 0 {q(ri,t0)}Z" fill="{("#7a4bff","#ffffff",ink)[c]}"/>')
    assert cnt==[137,156,783]
    return bg,'\n'.join(g)

# ---------- D. Projection: one item, projected out to three readings
def projection():
    bg,cream,ink='#2c4a34','#f3f0e6','#16201a'; g=[]
    for y in range(6):
        for x in range(12):
            X,Y=x*176-20,y*206-10; k=44
            g.append(f'<polygon points="{S([(X+k,Y),(X+160-k,Y),(X+160,Y+k),(X+160,Y+160-k),(X+160-k,Y+160),(X+k,Y+160),(X,Y+160-k),(X,Y+k)])}" fill="none" stroke="#385a41" stroke-width="2"/>')
    sx,sy,s=600,770,150
    src=[(sx,sy),(sx+s,sy),(sx+s,sy+s),(sx,sy+s)]
    pan=[(980,70,330,'C1',('#b99bff','#8a63e8','#d6c6ff'),(3,0)),(1490,300,360,'C2',('#ffd22e','#e0a800','#ffe88a'),(0,3)),(1130,690,320,'C3',('#ff6a2b','#d24610','#ffa071'),(3,2))]
    shared={(0,0),(1,1),(2,1),(1,2),(2,3)}
    for x,y,w,name,cols,odd in pan:
        c=[(x,y),(x+w,y),(x+w,y+w),(x,y+w)]
        # corners that form the outer edges of the beam, seen from the source
        ang=math.atan2(y+w/2-sy-s/2,x+w/2-sx-s/2); nx,ny=-math.sin(ang),math.cos(ang)
        ex=lambda ps:(min(ps,key=lambda p:p[0]*nx+p[1]*ny),max(ps,key=lambda p:p[0]*nx+p[1]*ny))
        (a0,a1),(b0,b1)=ex(src),ex(c); N=5
        mix=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
        for i in range(N):
            g.append(poly([mix(a0,a1,i/N),mix(b0,b1,i/N),mix(b0,b1,(i+1)/N),mix(a0,a1,(i+1)/N)],(cols[0],cols[1],cols[2],cols[1],cols[0])[i],ink,2))
    for x,y,w,name,cols,odd in pan:
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{w}" fill="{cream}" stroke="{ink}" stroke-width="2.5"/>')
        g.append(f'<text x="{x+24}" y="{y+52}" font-size="38" font-weight="520" letter-spacing="-1" fill="{ink}">{name}</text>')
        m=w*.19; d=(w-2*m)/3; top=y+w*.29; dy=(w-w*.29-w*.13)/3
        for j in range(4):
            for i in range(4):
                X,Y=x+m+i*d,top+j*dy; r=w*.062
                if (i,j) in shared: g.append(circ(X,Y,r,ink))
                elif (i,j)==odd: g.append(circ(X,Y,r,cols[0],ink,2.5))
                else: g.append(circ(X,Y,r,'none',ink,2))
    g.append(f'<rect x="{sx}" y="{sy}" width="{s}" height="{s}" fill="{ink}" stroke="{ink}" stroke-width="2"/>')
    for i,wd in enumerate((94,72,94,50)): g.append(f'<rect x="{sx+28}" y="{sy+34+i*24}" width="{wd}" height="9" fill="{cream}"/>')
    return bg,'\n'.join(g)

SLIDES=[
 ('A','tracks',tracks,'#ffffff','Three coders on<br>the same track','left:90px;bottom:300px;font-size:104px','We run side by side most of the way. This review looks at where we drift, and how we rejoin.','left:94px;bottom:86px;width:560px','Three colored tracks run together, one per coder. Two drift apart and rejoin.'),
 ('B','panels',panels,'#15181b','Same items,<br>read three times','left:90px;top:80px;font-size:112px','White dots mark where a coder saw something different.','left:94px;top:334px;width:640px','Three upright panels, one per coder, carry almost the same dot pattern.'),
 ('C','field',field,'#17151c','1,076 items,<br>coded three times','left:90px;top:72px;font-size:116px','','','1,076 dashes, one per item. 783 are black, 156 white and 137 violet.'),
 ('D','projection',projection,'#f3f0e6','One item,<br>three readings','left:90px;top:80px;font-size:120px','Every item is coded by all three of us. Agreement is how often the answers match.','left:94px;bottom:86px;width:430px','One document projects colored beams to three panels, one per coder. Each panel shows shared codes and one that differs.'),
]
KEY='''<ul class="key"><li><i style="background:#17151c"></i><b>783</b> matched exactly</li><li><i style="background:#fff"></i><b>156</b> partly matched</li><li><i style="background:#7a4bff"></i><b>137</b> to talk through</li></ul>'''
def main():
    font=base64.b64encode(open(os.path.join(HERE,'mona.woff2'),'rb').read()).decode()
    body=''
    for L,n,fn,fg,h,hs,c,cs,alt in SLIDES:
        bg,svg=fn()
        body+=f'''
<section class="frame" id="{n}" aria-label="Variation {L}">
  <div class="slide" style="background:{bg};color:{fg}">
    <svg class="art" viewBox="0 0 1920 1080" role="img" aria-label="{alt}">
{svg}
    </svg>
    <h2 style="{hs}">{h}</h2>
    {f'<p class="cap" style="{cs}">{c}</p>' if c else KEY}
  </div>
</section>'''
    html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Title slide variations</title>
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ background:#0c0d0e; font-family:"Mona Sans","Instrument Sans",sans-serif; }}
  /* Each slide is 1920 x 1080 and scales to the window; scroll for the next */
  .frame {{ position:relative; width:calc(1920px * var(--fit,1)); height:calc(1080px * var(--fit,1)); margin:0 auto 28px; overflow:hidden; }}
  .slide {{ position:absolute; left:0; top:0; width:1920px; height:1080px; transform-origin:0 0; transform:scale(var(--fit,1)); overflow:hidden; }}
  .art {{ position:absolute; inset:0; width:100%; height:100%; }}
  h2 {{ position:absolute; line-height:1.0; letter-spacing:-.045em; font-weight:400; }}
  .cap {{ position:absolute; font-size:30px; line-height:1.35; }}
  .key {{ position:absolute; left:94px; top:352px; list-style:none; font-size:30px; line-height:1.6; }}
  .key b {{ font-weight:600; }}
  .key i {{ display:inline-block; width:40px; height:17px; margin-right:18px; vertical-align:2px; }}
</style></head><body>{body}
<script>
  const fit=()=>document.documentElement.style.setProperty('--fit',Math.min(document.documentElement.clientWidth/1920,innerHeight/1080));
  addEventListener('resize',fit);fit();
</script>
<!-- Mona Sans, SIL Open Font License 1.1 -->
<style>@font-face{{font-family:"Mona Sans";font-weight:200 900;font-stretch:75% 125%;src:url(data:font/woff2;base64,{font}) format("woff2");}}</style>
</body></html>'''
    open(os.path.join(HERE,'..','title-variations.html'),'w').write(html)
main()
