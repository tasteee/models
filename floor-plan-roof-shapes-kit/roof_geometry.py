"""Original Blender-independent roof geometry for the Real Floor Plans kit.

Arguments and output vertices are in inches. X right, Y rear, Z up, origin grade.
The roof skins are one coherent closed shell with shared ridge/valley vertex indices;
no surface behind an intersecting volume is left overlapping a visible deck.
"""
import math

def _vec_equal(a,b,tol=1e-9):
    return all(abs(i-j)<=tol for i,j in zip(a,b))

def _clean(points):
    p=[]
    for q in points:
        q=tuple(q)
        if not p or not _vec_equal(q,p[-1]):p.append(q)
    if len(p)>2 and _vec_equal(p[0],p[-1]):p.pop()
    return p

def _cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def _area(p):
    return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))/2

def triangles_ear(points):
    p=list(points)
    if _area(p)<0:p.reverse()
    tri=[]
    while len(p)>3:
        n=len(p)
        for i,b in enumerate(p):
            a,c=p[i-1],p[(i+1)%n]
            if _cross(a,b,c)<=1e-9:continue
            others=[x for j,x in enumerate(p) if j not in (i,(i-1)%n,(i+1)%n)]
            if any(min(_cross(a,b,x),_cross(b,c,x),_cross(c,a,x))>=-1e-9 for x in others):
                continue
            tri.append((a,b,c));p.pop(i);break
        else:raise ValueError(f'Roof polygon has no valid ear: {p}')
    if len(p)==3:
        assert _cross(*p)>1e-9,p
        tri.append(tuple(p))
    return tri

def roof_shell(patches,height,thickness=6):
    """Build closed opaque deck, bottom and edge mesh from nonoverlapping XY patches."""
    if thickness<=0:raise ValueError('positive vertical thickness required')
    # Edge incidence uses the exact same XY coordinate keys as face vertices.
    V=[];F=[];M=[];lookup={};edges={}
    def vid(q):
        q=tuple(0.0 if abs(d)<1e-11 else round(d,9) for d in q)
        if q not in lookup:lookup[q]=len(V);V.append(q)
        return lookup[q]
    def add(f,m):
        assert len(set(f))==len(f)
        F.append(tuple(f));M.append(m)
    for pts in patches:
        p=_clean(pts)
        if _area(p)<0:p.reverse()
        for a,b in zip(p,p[1:]+p[:1]):
            k=tuple(sorted((a,b)));edges.setdefault(k,[]).append((a,b))
        for t in triangles_ear(p):
            lo=tuple(vid((x,y,height(x,y))) for x,y in t)
            hi=tuple(vid((x,y,height(x,y)+thickness)) for x,y in t)
            add(hi,'roof');add(lo[::-1],'roof-under')
    for matches in edges.values():
        if len(matches)==1:
            (a,b),=matches
            lo0=vid((*a,height(*a)));lo1=vid((*b,height(*b)))
            hi0=vid((*a,height(*a)+thickness));hi1=vid((*b,height(*b)+thickness))
            add((lo0,lo1,hi1,hi0),'trim')
        elif len(matches)!=2 or matches[0]!=matches[1][::-1]:
            raise ValueError(f'Nonconforming roof patch edge {matches}')
    return dict(verts=V,faces=F,materials=M,footprint_patches=patches)

def shed_roof(width,depth,eave=99,pitch=4/12,overhang=12,thickness=6):
    if min(width,depth,eave,pitch)<=0 or overhang<0:raise ValueError('invalid dimensions')
    o=overhang
    p=[(-o,-o),(width+o,-o),(width+o,depth+o),(-o,depth+o)]
    return roof_shell([p],lambda x,y:eave+pitch*y,thickness)

def hip_roof(width,depth,eave=99,pitch=4/12,overhang=12,thickness=6):
    if min(width,depth,eave,pitch)<=0 or overhang<0:raise ValueError('invalid dimensions')
    def poly(w,d):
        r=d/2;o=overhang
        a,b,c,e=(-o,-o),(w+o,-o),(w+o,d+o),(-o,d+o)
        p,q=(r,r),(w-r,r)
        return [[a,b,q,p],[b,c,q],[c,e,p,q],[e,a,p]]
    patch=poly(width,depth) if width>=depth else [[(y,x) for x,y in face] for face in poly(depth,width)]
    return roof_shell(patch,lambda x,y:eave+pitch*min(x,width-x,y,depth-y),thickness)

def cross_gable_roof(width,depth,wing_width,wing_length,eave=99,pitch=4/12,overhang=12,thickness=6):
    """Equal-pitch, flush-east L cross-gable. Wing extends behind main rectangle.

    Width > wing_width <= depth ensures the rear-facing intersecting ridge
    dies inside the main rear slope. Returned valley polylines are world coordinates
    from near eave to the top of skin at the wing ridge's dead end.
    """
    if min(width,depth,wing_width,wing_length,eave,pitch)<=0 or not width>wing_width or wing_width>depth or overhang<0:
        raise ValueError('Require 0 < wing_width < width, wing_width <= depth and positive lengths.')
    o=overhang;ex=width+o;ey=depth+o;rx=width-wing_width/2;ry=depth-wing_width/2
    wx=width-wing_width-o;back=depth+wing_length+o
    ridge=depth/2;a=(-o,-o);b=(ex,-o);c=(ex,ridge);d=(-o,ridge)
    q=(rx,ry);lt=(wx,ey);rt=(ex,ey);wl=(wx,back);wc=(rx,back);wr=(ex,back);left=(-o,ey)
    # At the maximum wing width the meeting point sits ON main ridge: split that
    # main ridge vertex into both the front and rear patch so the seam remains closed.
    if abs(ry-ridge)<1e-9:
        patch=[[a,b,c,q,d],[d,q,lt,left],[q,c,rt],
               [lt,q,wc,wl],[q,rt,wr,wc]]
    else:
        patch=[[a,b,c,d],[d,c,rt,q,lt,left],[lt,q,wc,wl],[q,rt,wr,wc]]
    def height(x,y):
        active=[]
        if y<=ey+1e-8:active.append(eave+pitch*min(y,depth-y))
        if x>=wx-1e-8 and y>=ridge-1e-8:active.append(eave+pitch*min(x-(width-wing_width),width-x))
        return max(active)
    out=roof_shell(patch,height,thickness)
    out['valleys']=[[(x,y,height(x,y)+thickness) for x,y in (lo,q)] for lo in (lt,rt)]
    # Datum exposed for separate flashings and procedural samples.
    out['top_height']=lambda x,y:height(x,y)+thickness
    out['ridges']={
        'main':[(x,ridge,height(x,ridge)+thickness) for x in (-o,ex)],
        'wing':[(rx,y,height(rx,y)+thickness) for y in (ry,back)]
    }
    return out

def valley_flashing(roof,index,half_width=3.0,clearance=.16,thickness=.18):
    """Thin closed liner with its own material; covers but never coplanar-overlies valley."""
    if min(half_width,clearance,thickness)<=0:raise ValueError('positive liner dimensions required')
    (x0,y0,z0),(x1,y1,z1)=roof['valleys'][index]
    # At the exterior heel, offset only along the eave X direction so the
    # physical liner ends at or inside the roof footprint. The east wing is flush:
    # to keep the right-hand ridge/eave tangent exact, both heel wings taper to zero.
    dx=x1-x0;dy=y1-y0;L=math.hypot(dx,dy);ux=dx/L;uy=dy/L
    n=(-uy,ux);rows=[]
    for t,w in ((.028,.22),(.115,1.0),(.84,1.0),(.97,.22)):
        cx=x0+t*dx;cy=y0+t*dy
        row=[]
        for side in [-1,0,1]:
            x=cx+side*n[0]*half_width*w;y=cy+side*n[1]*half_width*w
            row.append((x,y,roof['top_height'](x,y)+clearance))
        rows.append(row)
    vs=[q for r in rows for q in r]
    vs=vs+[(x,y,z+thickness) for x,y,z in vs];n0=len(vs)//2;fs=[];m=[]
    def f(p,key):fs.append(p);m.append(key)
    for j in range(3):
        for a in range(2):
            i=3*j+a
            f((i+n0,i+n0+1,i+n0+4,i+n0+3),'valley')
            f((i+3,i+4,i+1,i),'valley')
    edge=(0,1,2,5,8,11,10,9,6,3)
    for i,a in enumerate(edge):
        b=edge[(i+1)%len(edge)];f((a,b,b+n0,a+n0),'valley')
    return dict(verts=vs,faces=[q[::-1] for q in fs],materials=m)
