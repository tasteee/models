"""Blender-independent modular parapet/roof geometry in inches, X frontage/Y rear/Z up."""
from math import isfinite,sqrt

def prism_profiles(rings,material,first=True,last=True):
    m=len(rings[0]);v=[tuple(q) for r in rings for q in r];faces=[];keys=[]
    for k in range(len(rings)-1):
        for i in range(m):
            j=(i+1)%m;faces.append((k*m+i,k*m+j,(k+1)*m+j,(k+1)*m+i))
            keys.append(material[i] if isinstance(material,(tuple,list)) else material)
    if first:faces.append(tuple(reversed(range(m))));keys.append('masonry')
    if last:faces.append(tuple(range((len(rings)-1)*m,len(rings)*m)));keys.append('masonry')
    return dict(verts=v,faces=faces,materials=keys)

PARAPET_PROFILE=((0,0),(8,0),(8,19.5),(8.62,19.5),(8.73,20.8),(8.32,22),
 (-.32,22),(-.71,20.8),(-.61,19.5),(-.01,19.5),(-.01,18.28),
 (-.54,18.28),(-.54,17.04),(-.86,17.04),(-.86,15.82),(-.40,15.82),(-.40,14.80),(0,14.80))
PARAPET_MATERIALS=('brick','brick','trim','trim','trim','trim','trim','trim','trim','brick','brick','cornice','cornice','cornice','cornice','cornice','brick','brick')

def parapet_run(width=48,stepped=False):
    if not isfinite(width) or width<=0 or stepped and width<32:raise ValueError('invalid run width')
    if stepped:
        a=width*.24
        stations=((0,0),(a,0),(a+1.25,14),(width-a-1.25,14),(width-a,0),(width,0))
    else:stations=((0,0),(width,0))
    def q(x,p,l):return (x,p[0],p[1]+(l if p[1]>0 else 0))
    return prism_profiles([[q(x,p,l) for p in PARAPET_PROFILE] for x,l in stations],PARAPET_MATERIALS)

def parapet_inside_leg_corner(span=12):
    if span<=9.0:raise ValueError('corner span must exceed wall section')
    a=[(span,d,z) for d,z in PARAPET_PROFILE]
    b=[(d,d,z) for d,z in PARAPET_PROFILE]
    c=[(d,span,z) for d,z in PARAPET_PROFILE]
    r=prism_profiles([a,b,c],PARAPET_MATERIALS)
    r['faces']=[q[::-1] for q in r['faces']]
    return r

def parapet_clipped_corner(width=240,clip=48,tail=12):
    if width<=clip+tail or min(clip,tail)<=9:raise ValueError('invalid corner width, cut or tail')
    l=width-clip;n=sqrt(2)-1
    rings=[[(l-tail,d,z) for d,z in PARAPET_PROFILE],
           [(l-d*n,d,z) for d,z in PARAPET_PROFILE],
           [(width-d,clip+d*n,z) for d,z in PARAPET_PROFILE],
           [(width-d,clip+tail,z) for d,z in PARAPET_PROFILE]]
    return prism_profiles(rings,PARAPET_MATERIALS)

def _cross(a,b):return a[0]*b[1]-a[1]*b[0]
def _lerp(a,b,p):return tuple(x+(y-x)*p for x,y in zip(a,b))
def low_slope_deck(width,depth=360,skin=5.5,outlet_half=4,drain_y=None,corner_cut=0):
    width,depth,skin,r,cut=(float(i) for i in (width,depth,skin,outlet_half,corner_cut))
    x=width*.5;y=depth*(2/3) if drain_y is None else float(drain_y)
    if not all(isfinite(i) for i in [width,depth,skin,r,y,cut]) or min(x,y,depth-y)<=r+1 or min(skin,r)<=0 or not 0<=cut<min(width*.49,depth*.49):
        raise ValueError('invalid drain, clip or deck dimensions')
    drop=min((min(x,y,depth-y)-r)/48,skin*.63)
    poly=[(0,0),(width-cut,0)]+([(width,cut)] if cut else [])+[(width,depth),(0,depth)]
    # Cut the convex perimeter by cardinal/corner rays. The small inner square
    # is connected through exactly matching rays, yielding a true drainage throat.
    rays=[(-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0)]
    outer=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        q=[(0,a)];d=(a[0]-x,a[1]-y);s=(b[0]-a[0],b[1]-a[1])
        for v in rays:
            f=_cross(s,v)
            if abs(f)<1e-10:continue
            t=-_cross(d,v)/f
            if 1e-9<t<1-1e-9:
                pt=_lerp(a,b,t)
                if (pt[0]-x)*v[0]+(pt[1]-y)*v[1]>0:q.append((t,pt))
        eps=0
        for t,pt in sorted(q):
            if not outer or max(abs(p-v) for p,v in zip(pt,outer[-1]))>1e-8:outer.append(pt)
    inner=[]
    for u,v in outer:
        s=r/max(abs(u-x),abs(v-y));inner.append((x+(u-x)*s,y+(v-y)*s))
    n=len(outer)
    A=[(u,v,0) for u,v in outer];B=[(u,v,-drop) for u,v in inner]
    C=[(u,v,-skin) for u,v in outer];D=[(u,v,-skin) for u,v in inner]
    verts=A+B+C+D;fs=[];M=[]
    def add(q,k):fs.append(q);M.append(k)
    for t in range(n):
        j=(t+1)%n
        # Fan sectors at an exterior diagonal may be nonplanar. Explicit split
        # along the membrane diagonal preserves repeated shared 3D edges.
        add((t,j,j+n),'membrane');add((t,j+n,t+n),'membrane')
        add((t+2*n,t+3*n,j+3*n,j+2*n),'under')
        add((t+2*n,j+2*n,j,t),'edge')
        add((t+n,j+n,j+3*n,t+3*n),'outlet')
    return dict(verts=verts,faces=fs,materials=M,dimensions=(width,depth),drain_center=(x,y,-drop),drain_drop=drop,outlet_half=r,skin=skin,clip=cut,perimeter=poly)
