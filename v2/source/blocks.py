"""Solid blocks seen from above: flat faces, no outlines. Shared by every v2 slide."""
import math
f=lambda v:f'{v:.1f}'
def poly(ps,fill): return f'<polygon points="{" ".join(f"{f(x)},{f(y)}" for x,y in ps)}" fill="{fill}" stroke="{fill}" stroke-width=".9" stroke-linejoin="round"/>'  # hair-thin stroke in the same color closes seams
class View:
    """Ground plane x right, y toward the viewer, z up. tilt=1 is straight down."""
    def __init__(s,cx,cy,tilt=.62): s.cx,s.cy,s.t,s.h=cx,cy,tilt,math.sqrt(1-tilt*tilt)
    def __call__(s,x,y,z=0): return (s.cx+x, s.cy+y*s.t-z*s.h)
def block(V,foot,z0,z1,top,sides):
    """Extrude a convex footprint. sides=(facing left, facing right) colors, chosen by which way each wall looks."""
    area=sum(x0*y1-x1*y0 for (x0,y0),(x1,y1) in zip(foot,foot[1:]+foot[:1]))
    if area<0: foot=foot[::-1]
    walls=[]
    for (x0,y0),(x1,y1) in zip(foot,foot[1:]+foot[:1]):
        nx,ny=(y1-y0),-(x1-x0)
        if ny>1e-6: walls.append(((y0+y1)/2,poly([V(x0,y0,z0),V(x1,y1,z0),V(x1,y1,z1),V(x0,y0,z1)],sides[0] if nx<0 else sides[1])))
    return [w for _,w in sorted(walls)]+[poly([V(x,y,z1) for x,y in foot],top)]
def ray(a,r0,r1,w0,w1,ox=0,oy=0):
    """Footprint of a wedge pointing at (ox,oy) along angle a (degrees, 90 = toward the viewer)."""
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); P=lambda r,o:(ox+c*r-s*o,oy+s*r+c*o)
    return [P(r0,-w0/2),P(r1,-w1/2),P(r1,w1/2),P(r0,w0/2)]
