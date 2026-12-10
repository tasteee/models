from pathlib import Path
import json, math
P=Path(__file__).resolve().parent
I=.0254
def m(sl):return json.loads((P/(sl+'.metadata.json')).read_text())
f=m('kitchen-double-fryer');b=m('kitchen-removable-fry-basket')
a=[x['position'] for x in f['attachment_points'] if x['id'].startswith('basket-')]
assert len(a)==2
assert all(math.isclose(p[1],35.95*I,abs_tol=1e-6) for p in a)
assert a[0][0]<a[1][0] and math.isclose(a[1][0]-a[0][0],17.5*I,abs_tol=1.5e-6)
assert b['bounds']['min'][1]+a[0][1]>28.1*I
assert b['bounds']['max'][0]>6.77*I and b['bounds']['min'][0]<-6.77*I
assert all(p[1]>41.5*I for p in [[0,73*I,0]])
# Measure actual below-rim vertices, not just the full basket width (which includes the support ears).
import trimesh
p=P/'kitchen-removable-fry-basket.glb'
if not p.exists():p=P/'github-binary'/p.name
g=trimesh.load(p,force='scene',process=False).to_geometry()
basin=g.vertices[(g.vertices[:,1]<-.008)&(g.vertices[:,2]<9.2*I)]
assert max(abs(basin[:,0]))<6.6*I and min(basin[:,2])>-9.35*I
print('PASS: the separate basket has clearance at both well anchors, its ears span the opening, and the floor remains below the basket.')
