"""Standalone numerical checks for the original House Shell roof module."""
from roof_system import build_roof,roof_datum,PARTS
from math import isclose

def test(over,rise):
    cfg=dict(W=8.233,D=10.3632,H=2.4384,T=.1524,rise=rise,over=over,roof_t=.1524,ceil_t=.15)
    W,D,H,T,R,O,Q,m,z=roof_datum(cfg)
    result=build_roof(cfg,lambda name,vs,fs,ms:(name,vs,fs,ms))
    assert list(result)==list(PARTS)
    assert tuple(len(result[i]) for i in PARTS)==(2,2,2 if over else 0,2,2,1)
    expected_ranges={"roof":(H-over*m,H+R+Q),"gable":(H,H+R)}
    seen=set();keyed={}
    for k,objs in result.items():
        for n,v,f,mat in objs:
            assert len(f)==len(mat)
            assert all(len(set(fp))>=3 for fp in f)
            for fp,mt in zip(f,mat):
                poly=[v[i] for i in fp]
                cnt=tuple(sorted(tuple(round(d,7) for d in q) for q in poly))
                assert cnt not in seen,(k,n,mt,cnt)
                seen.add(cnt);keyed.setdefault(mt,[]).append(poly)
    # Exact left and right rim datum and pitch under the gables.
    for xs in [(-O,H-m*O),(0,H),(W*.5,H+R),(W,H),(W+O,H-m*O)]:
        assert isclose(z(xs[0]),xs[1],abs_tol=1e-9)
    for part,shift in [('roof',Q),('roof-under',0),('soffit',0)]:
        for poly in keyed.get(part,[]):
            for x,y,h in poly:assert isclose(h,z(x)+shift,abs_tol=1e-9)
    # Interior underside must touch exactly the inside gable face and not run
    # underneath either solid gable; test face coordinates after real callback.
    yf={p[1] for poly in keyed['roof-under'] for p in poly}
    assert yf=={T,D-T}
    ysiding={p[1] for poly in keyed['siding'] for p in poly}
    assert ysiding=={0,D}
    yint={p[1] for poly in keyed['interior'] for p in poly}
    assert yint==yf
    # Ensure all four miter diagonals close. The strip shapes share both ends
    # of each cut with the two independent trim object lists.
    if over:
        verts=lambda objs:{tuple(round(i,9) for i in p) for _,v,_,_ in objs for p in v}
        shared=verts(result['fascia']) & verts(result['rake'])
        assert len(shared)>=16,len(shared)
    return len(seen)

if __name__=='__main__':
    print("roof exact pitch/exterior UV face groups, gable seams and fascia/rake returns verified:",
          test(.3048,1.3722),test(.4572,2.7444),test(0,1.3722))
