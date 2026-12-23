"""Deck v2, "One point": solid blocks, one color per coder, heading for the same place. Run: python3 v2.py"""
import base64, math, os
from blocks import *
HERE=os.path.dirname(os.path.abspath(__file__))
AUB,ORG,BLU,PNK,OFF='#340716','#ff4a1c','#c8daff','#f49bff','#faf5f2'
#        top, (wall facing left, wall facing right)
CODER=[(BLU,('#7f9be0','#a3bbf3')),('#5a1230',('#2a0412','#430a20')),(PNK,('#b95ccb','#d67be6'))]

# 1 ---- five blocks per coder; four reach the middle and one stops short, the same for everyone
def title():
    V=View(1392,590,.66); h=104; items=[]
    for k,(mid,span,short) in enumerate(((-90,58,1),(-1,80,3),(90,64,3))):
        for i in range(5):
            a=mid-span/2+span*i/4; r1=960 if (k,i)==(2,4) else 1300; r0=150
            if i==short: r0=400
            items.append((math.sin(math.radians(a)),a,r0,r1,k))
    def draw(a,r0,r1,k):
        w=lambda r:14+r*.104; top,sides=CODER[k]
        dx,dy=300*math.cos(math.radians(a)),300*math.sin(math.radians(a))*V.t
        return f'<g class="arrive" style="--x:{dx:.0f}px;--y:{dy:.0f}px">'+''.join(block(V,ray(a,r0,r1,w(r0),w(r1)),0,h,top,sides))+'</g>'
    R=92; (x,y0),(_,y1)=V(0,0,h),V(0,0,0); ry=R*V.t
    drum=f'<path d="M{f(x-R)} {f(y0)}V{f(y1)}A{R} {f(ry)} 0 0 0 {f(x+R)} {f(y1)}V{f(y0)}Z" fill="#d9c6c4"/><ellipse cx="{f(x)}" cy="{f(y0)}" rx="{R}" ry="{f(ry)}" fill="{OFF}"/>'
    items.sort(); back=[i for i in items if i[0]<.2]; front=[i for i in items if i[0]>=.2]
    return '\n'.join([draw(*i[1:]) for i in back]+[drum]+[draw(*i[1:]) for i in front])

def T(cls,x,y,w,html,style=''): return f'<div class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;{style}">{html}</div>'
def slides():
    yield 'title',ORG,AUB,title(),'Three bundles of solid blocks, one color per coder, point at the same white disc. One block in each bundle stops short.',\
      '<h1 style="left:84px;top:58px">Three<br>people,<br>one<br>answer</h1>'+T('p',94,902,470,'One color per coder. Where we agree, we all reach the middle.')

CSS='''
  * { box-sizing:border-box; margin:0; padding:0; }
  html { scroll-snap-type:y proximity; }
  body { background:#1c040c; font-family:"Instrument Sans",sans-serif; }
  /* Each slide is 1920 x 1080 and scales to the window. Scroll, or use the arrow keys. */
  .frame { position:relative; width:calc(1920px*var(--fit,1)); height:calc(1080px*var(--fit,1)); margin:0 auto 24px; overflow:hidden; scroll-snap-align:center; }
  .frame:last-of-type { margin-bottom:0; }
  .slide { position:absolute; left:0; top:0; width:1920px; height:1080px; transform-origin:0 0; transform:scale(var(--fit,1)); overflow:hidden; }
  .slide > * { position:absolute; }
  .art { inset:0; width:100%; height:100%; }
  h1,h2 { font-family:"Source Serif 4",serif; font-optical-sizing:auto; font-weight:340; letter-spacing:-.04em; }
  h1 { font-size:204px; line-height:.94; }
  .p { font-size:30px; line-height:1.35; }
  @media (prefers-reduced-motion:no-preference) {
    .play .arrive { animation:arrive 1.5s cubic-bezier(.16,1,.3,1) both; }
    @keyframes arrive { from { transform:translate(var(--x),var(--y)); } }
  }
  @media print { *, .play * { animation:none !important; stroke-dasharray:none !important; } @page { size:1920px 1080px; margin:0; } .frame { width:1920px; height:1080px; margin:0; break-after:page; } .slide { transform:none; } * { print-color-adjust:exact; -webkit-print-color-adjust:exact; } }
'''
def build(slides=slides,path='inter-coder-agreement-deck-v2.html',css=CSS,title_text='Three people, one answer'):
    b64=lambda n:base64.b64encode(open(os.path.join(HERE,n),'rb').read()).decode(); body=''
    for n,bg,fg,svg,alt,text in slides():
        body+=f'\n<section class="frame" id="{n}"><div class="slide" style="background:{bg};color:{fg}">\n<svg class="art" viewBox="0 0 1920 1080" role="img" aria-label="{alt}">\n{svg}\n</svg>\n{text}\n</div></section>'
    open(os.path.join(HERE,'..',path),'w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_text}</title>
<style>{css}</style></head><body>{body}
<script>
  const frames=[...document.querySelectorAll('.frame')];
  const fit=()=>document.documentElement.style.setProperty('--fit',Math.min(document.documentElement.clientWidth/1920,innerHeight/1080));
  addEventListener('resize',fit); fit();
  const seen=new IntersectionObserver(es=>es.forEach(e=>{{ if(e.isIntersecting){{ e.target.classList.add('play'); seen.unobserve(e.target); }} }}),{{threshold:.4}});
  frames.forEach(s=>seen.observe(s));
  addEventListener('keydown',e=>{{
    const step={{ArrowRight:1,ArrowDown:1,PageDown:1,' ':1,ArrowLeft:-1,ArrowUp:-1,PageUp:-1}}[e.key]; if(!step) return;
    e.preventDefault();
    const mid=innerHeight/2, gap=s=>{{const r=s.getBoundingClientRect();return Math.abs(r.top+r.height/2-mid)}};
    const now=frames.reduce((a,s,i)=>gap(s)<gap(frames[a])?i:a,0);
    frames[Math.max(0,Math.min(frames.length-1,now+step))].scrollIntoView({{block:'center'}});
  }});
</script>
<!-- Source Serif 4 and Instrument Sans, SIL Open Font License 1.1 -->
<style>@font-face{{font-family:"Source Serif 4";font-weight:200 900;src:url(data:font/woff2;base64,{b64('serif.woff2')}) format("woff2");}}
@font-face{{font-family:"Source Serif 4";font-style:italic;font-weight:200 900;src:url(data:font/woff2;base64,{b64('serif-italic.woff2')}) format("woff2");}}
@font-face{{font-family:"Instrument Sans";font-weight:400 700;src:url(data:font/woff2;base64,{b64('sans.woff2')}) format("woff2");}}</style>
</body></html>''')
if __name__=='__main__': build(path='options/title-fan.html')
