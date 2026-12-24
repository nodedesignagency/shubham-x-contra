"""Two-color editions of deck v2. One color = we agree, orange = we differ, plus tints and shades of those two only.
Run: python3 bichrome.py  ->  ../inter-coder-agreement-deck-v2-bichrome.html and ...-v2-pink-orange.html"""
import re
from deck_v2 import deck, V2, build
BLUE_ORANGE={ # aubergine -> deep blue
 '#340716':'#0b1a52','#4a1028':'#152a72','#5e1a37':'#2b4396','#1c040c':'#050d2c','#7a5560':'#52619c','#cdb6bd':'#a8b8ea',
 # warm white -> cool white
 '#faf5f2':'#f4f7ff','#ddd0d0':'#d3ddf7',
 # pink blocks -> mid blue; pink ground -> orange tint
 '#f9c4ff':'#b3c6fb','#d67be6':'#7d9af0','#f49bff':'#98b0f6','#f7b5ff':'#ffd2c2'}
PINK_ORANGE={ # aubergine -> deep plum
 '#340716':'#450a33','#4a1028':'#5e1448','#5e1a37':'#7d2962','#1c040c':'#22041a','#7a5560':'#8a4a74','#cdb6bd':'#e8b6d6',
 # warm white -> pink white
 '#faf5f2':'#fff5fb','#ddd0d0':'#f1d5e6',
 # blue ground and blocks -> pink
 '#c8daff':'#ffd0ec','#8aa6f5':'#ff9ddb','#3f63d6':'#d13f9f','#5b7eea':'#f266bf',
 # pink blocks -> pale pink; pink ground -> orange tint
 '#f9c4ff':'#ffe3f4','#d67be6':'#ec93cb','#f49bff':'#f9afdc','#f7b5ff':'#ffd3b0',
 # a more golden orange, so it stays clear of the pink
 '#ff4a1c':'#ff6a13','#d23409':'#d94e00','#ff8a63':'#ffa066'}
def edition(m,path):
    swap=lambda s:re.sub(r'#[0-9a-fA-F]{6}\b',lambda x:m.get(x[0].lower(),x[0]),s)
    def slides():
        for n,bg,fg,svg,alt,text in deck(): yield n,swap(bg),swap(fg),swap(svg),re.sub(r'\bblue\b','pink',alt) if m is PINK_ORANGE else alt,swap(text)
    build(slides,path,swap(V2),'How our answers stack up')
if __name__=='__main__':
    edition(BLUE_ORANGE,'inter-coder-agreement-deck-v2-bichrome.html')
    edition(PINK_ORANGE,'inter-coder-agreement-deck-v2-pink-orange.html')
