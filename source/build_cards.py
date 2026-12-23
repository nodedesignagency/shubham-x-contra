"""Draws the lilac alternative title only (../title-lilac.html). The deck itself is built by deck.py"""
import base64
from cards import scene,VARS
font=base64.b64encode(open('mona.woff2','rb').read()).decode()
def page(P,path,frame):
    svg,_=scene(P)
    open(path,'w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Where our coding lines up</title>
<style>
  :root {{ --ground: {P['bg']}; --text: {P['fg']}; --quiet: {P['mut']}; }}
  * {{ box-sizing: border-box; margin: 0; }}
  html, body {{ height: 100%; }}
  body {{ background: {frame}; overflow: hidden; }}

  /* Fixed 1920 x 1080 slide, scaled to fit the window */
  .slide {{
    position: absolute; left: 50%; top: 50%;
    width: 1920px; height: 1080px; overflow: hidden;
    transform: translate(-50%, -50%) scale(var(--fit, 1));
    background: var(--ground); color: var(--text);
    font-family: "Mona Sans", "Instrument Sans", sans-serif;
  }}
  .art {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  h1 {{
    position: absolute; left: 90px; top: 80px;
    font-size: 116px; line-height: 1.02; letter-spacing: -.045em; font-weight: 360;
  }}
  h1 span {{ display: block; }}
  h1 .yet {{ color: var(--quiet); }}
  .caption {{
    position: absolute; left: 94px; bottom: 86px; width: 480px;
    font-size: 30px; line-height: 1.35;
  }}

  /* Light travels down through the cards once, then holds */
  @media (prefers-reduced-motion: no-preference) {{
    #light-1, #light-2, #light-3 {{ animation: fall .7s cubic-bezier(.5, 0, .2, 1) both; }}
    #light-1 {{ animation-delay: .35s; }}
    #light-2 {{ animation-delay: .85s; }}
    #light-3 {{ animation-delay: 1.35s; }}
    @keyframes fall {{ from {{ clip-path: inset(0 0 100% 0); }} to {{ clip-path: inset(0 0 0 0); }} }}
  }}
</style>
</head>
<body>
  <main class="slide">
    <!-- Three punched cards, 33 slots each. 24 of 33 rays pass all three (72.7%), matching 783 of 1,076 items (72.8%).
         Nine rays stop, three on each card, so no coder is singled out. -->
    <svg class="art" viewBox="0 0 1920 1080" role="img" aria-label="Three stacked punched cards, one per coder. Yellow light passes where all three match and orange light stops where one differs.">
{svg}
    </svg>
    <h1><span>Where our</span> <span>coding lines up</span> <span class="yet">and where it</span> <span class="yet">doesn’t yet</span></h1>
    <p class="caption">One card per coder. Light reaches the bottom only where all three match: 72.8% of items.</p>
  </main>
  <script>
    const fit = () => document.documentElement.style.setProperty('--fit', Math.min(innerWidth / 1920, innerHeight / 1080));
    addEventListener('resize', fit); fit();
  </script>
  <!-- Mona Sans, SIL Open Font License 1.1, embedded so the file works on its own -->
  <style>@font-face {{ font-family: "Mona Sans"; font-weight: 200 900; font-stretch: 75% 125%; src: url(data:font/woff2;base64,{font}) format("woff2"); }}</style>
</body>
</html>
''')
import os; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
page(VARS['d'],R+'title-lilac.html','#17131f')
