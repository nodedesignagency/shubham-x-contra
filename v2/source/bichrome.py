"""Two-color edition of deck v2: blue = we agree, orange = we differ, plus tints and shades of those two only.
Run: python3 bichrome.py  ->  ../inter-coder-agreement-deck-v2-bichrome.html"""
import re
from deck_v2 import deck, V2, build
INK='#0b1a52'
MAP={ # aubergine -> deep blue
 '#340716':INK,'#4a1028':'#152a72','#5e1a37':'#2b4396','#1c040c':'#050d2c','#7a5560':'#52619c','#cdb6bd':'#a8b8ea',
 # warm white -> cool white
 '#faf5f2':'#f4f7ff','#ddd0d0':'#d3ddf7',
 # pink blocks -> mid blue; pink ground -> orange tint
 '#f9c4ff':'#b3c6fb','#d67be6':'#7d9af0','#f49bff':'#98b0f6','#f7b5ff':'#ffd2c2'}
swap=lambda s:re.sub(r'#[0-9a-fA-F]{6}\b',lambda m:MAP.get(m[0].lower(),m[0]),s)
def slides():
    for n,bg,fg,svg,alt,text in deck(): yield n,swap(bg),swap(fg),swap(svg),alt,swap(text)
if __name__=='__main__': build(slides,'inter-coder-agreement-deck-v2-bichrome.html',swap(V2),'How our answers stack up')
