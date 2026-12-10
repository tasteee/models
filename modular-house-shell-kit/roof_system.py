"""Tick-derived authored roof shell. Distances passed into build_roof are metres."""
from __future__ import annotations
from math import isfinite

PARTS=("gable","roof","soffit","fascia","rake","ridge")

def roof_datum(cfg):
    """Return W,D,H,T,rise,over,thickness,pitch and a roof underside height function."""
    W,D,H,T,R,O,Q=(float(cfg[k]) for k in ('W','D','H','T','rise','over','roof_t'))
    if not all(isfinite(i) for i in (W,D,H,T,R,O,Q)) or min(W,D,H,T,R,Q)<=0 or O<0 or D<=2*T:
        raise ValueError("Roof requires W,D,H,T,rise,roof_t > 0, over >= 0, D > 2*T.")
    m=2*R/W
    def underside(x):return H+m*min(x,W-x)
    return W,D,H,T,R,O,Q,m,underside

def build_roof(cfg, mesh, mt=None):
    """Build a keyed dict of bpy object lists via mesh(name,verts,faces,material_keys).

    Coord: Blender +Z up. Split roof halves meet at x=W/2, ridge axis +Y.
    Roof skin thickness is vertical. Ridge flashing is rendered as a shallow cover.
    Faces at the gable/skin and left/right/ridge interfaces are omitted, not stacked.
    Soffit strips are panels of the same plane, not overlays on the underside.
    """
    W,D,H,T,R,O,Q,m,z=roof_datum(cfg)
    C=W/2; xlo=-O; xhi=W+O; ylo=-O; yhi=D+O
    out={p:[] for p in PARTS}

    def add(part,name,polys):
        vs=[];fs=[];materials=[];lookup={}
        for points,key,normal in polys:
            ps=[tuple(i) for i in points]
            if len(set(ps))!=len(ps):continue
            a,b,c=ps[:3];u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)]
            cross=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
            if sum(i*i for i in cross)<1e-24:continue
            if sum(i*j for i,j in zip(cross,normal))<0:ps.reverse()
            f=[]
            for p in ps:
                if p not in lookup:lookup[p]=len(vs);vs.append(p)
                f.append(lookup[p])
            fs.append(tuple(f));materials.append(key)
        if fs:out[part].append(mesh(name,vs,fs,materials))

    def rect(x0,x1,y0,y1,d,key,normal):
        return ([(x0,y0,z(x0)+d),(x1,y0,z(x1)+d),
                 (x1,y1,z(x1)+d),(x0,y1,z(x0)+d)],key,normal)

    def ranges(points):
        vals=sorted(set(points))
        return [(a,b) for a,b in zip(vals,vals[1:]) if b-a>1e-10]

    for side, a0,a1,outer in [('West',xlo,C,0),('East',C,xhi,W)]:
        # Roof underside stops at gable thickness. Exterior ceiling strips remain
        # flat to the original sloping datum, forming continuous eaves around gables.
        xs=ranges([a0,a1,outer])
        ys=ranges([ylo,0,T,D-T,D,yhi])
        skin=[];soff=[]
        for xa,xb in xs:
            for ya,yb in ys:
                skin.append(rect(xa,xb,ya,yb,Q,'roof',(0,0,1)))
                xm=(xa+xb)/2;ym=(ya+yb)/2
                if 0<xm<W and 0<ym<D:
                    if T<ym<D-T:skin.append(rect(xa,xb,ya,yb,0,'roof-under',(0,0,-1)))
                    # The gable fills the interface below: never paint both surfaces.
                else:
                    soff.append(rect(xa,xb,ya,yb,0,'soffit',(0,0,-1)))
        add("roof",f"Roof deck • {side}",skin)
        add("soffit",f"Soffit panel assembly • {side}",soff)

    # Thick wedge gables. Facial material is split exactly at the exterior/interior
    # opposed faces; there is no horizontal bottom face stacking with wall tops.
    # Positive-width wedges are a closed part of the combined wall-and-roof shell,
    # but deliberately open on both external interfaces in the standalone edit view.
    for wy,iy,ny,label in [(0,T,-1,'Front'),(D,D-T,1,'Back')]:
        def gable(y):return [(0,y,H),(W,y,H),(C,y,H+R)]
        add("gable",f"Gable filler • {label}",[(gable(wy),'siding',(0,ny,0)),
            (gable(iy),'interior',(0,-ny,0))])

    # The outer fascia/rake are the actual roof boundary faces, not decals over
    # a second surface. A shallow lower return closes the exposed board behind
    # them. Its two legs meet on a diagonal at all four roof corners.
    board=min(.0254,O*.45,D*.18,W*.18)
    drop=min(.0762,.60*Q) if board>1e-9 else 0.0
    for x,nx,label in [(xlo,-1,'West'),(xhi,1,'East')]:
        outer=[];a=z(x);inside=x-nx*board;u=z(inside)
        for ya,yb in ranges([ylo,0,T,D-T,D,yhi]):
            outer.append(([(x,ya,a-drop),(x,yb,a-drop),
                           (x,yb,a+Q),(x,ya,a+Q)],'trim',(nx,0,0)))
        if board>1e-9:
            outer.append(([(x,ylo,a-drop),(x,yhi,a-drop),
                           (inside,yhi-board,u-drop),(inside,ylo+board,u-drop)],
                          'edge',(0,0,-1)))
            outer.append(([(inside,ylo+board,u-drop),(inside,yhi-board,u-drop),
                           (inside,yhi-board,u),(inside,ylo+board,u)],
                          'trim',(-nx,0,0)))
        add("fascia",f"Fascia edge • {label}",outer)
    for y,ny,label in [(ylo,-1,'Front'),(yhi,1,'Back')]:
        arr=[];inside=y-ny*board
        for a,b in ranges([xlo,0,C,W,xhi]):
            arr.append(([(a,y,z(a)-drop),(b,y,z(b)-drop),
                         (b,y,z(b)+Q),(a,y,z(a)+Q)],'trim',(0,ny,0)))
        if board>1e-9:
            for a,b,ai,bi in [(xlo,C,xlo+board,C),(C,xhi,C,xhi-board)]:
                arr.append(([(a,y,z(a)-drop),(b,y,z(b)-drop),
                             (bi,inside,z(bi)-drop),(ai,inside,z(ai)-drop)],
                            'edge',(0,0,-1)))
                arr.append(([(ai,inside,z(ai)-drop),(bi,inside,z(bi)-drop),
                             (bi,inside,z(bi)),(ai,inside,z(ai))],
                            'trim',(0,-ny,0)))
        add("rake",f"Rake edge • {label}",arr)

    # Simple continuous fitted cap. The lower fold follows the deck top and
    # seats exactly on it so the end cap never overlays the rake.
    half=min(.127,W*.24)
    lift=min(.029,max(.009,.18*Q))
    inset=0.0 # cap end meets, but never overlays, the rake top line
    rim=[(C-half,z(C-half)+Q-inset),(C-half,z(C-half)+Q+lift*.68),
         (C-half*.72,z(C-half*.72)+Q+lift),(C,z(C)+Q+lift),
         (C+half*.72,z(C+half*.72)+Q+lift),
         (C+half,z(C+half)+Q+lift*.68),(C+half,z(C+half)+Q-inset)]
    # Default run is a whole continuous segment (may be cut only along this local axis).
    ridge=[]
    for (xa,za),(xb,zb) in zip(rim,rim[1:]):
        nw=-1 if xa==xb==C-half else 1 if xa==xb else 0
        ridge.append(([(xa,ylo,za),(xb,ylo,zb),(xb,yhi,zb),(xa,yhi,za)],
                     'ridge',(nw,0,1 if nw==0 else 0)))
    end_rim=rim+[(C,z(C)+Q-inset)]
    for y,ny in [(ylo,-1),(yhi,1)]:
        # Only the cap above the deck edge is painted on this end plane.
        ridge.append(([(x,y,h) for x,h in end_rim],'ridge',(0,ny,0)))
    add("ridge","Roof ridge cap",ridge)
    return out
