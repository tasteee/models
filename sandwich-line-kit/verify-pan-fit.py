# Run beside the published GLBs or at the release root with github-binary.
import json
from pathlib import Path
import numpy as np
import trimesh
P=Path(__file__).resolve().parent
def get(s):
 p=P/(s+'.glb');return p if p.exists() else P/'github-binary'/(s+'.glb')
def mesh(s):
 return trimesh.load(get(s),force='scene',process=False).to_geometry()
def meta(s):
 return json.loads((P/(s+'.metadata.json')).read_text())
def vertical_hits(tris,x,z):
 q=tris[:,:,[0,2]]
 a=q[:,0];b=q[:,1]-a;c=q[:,2]-a
 p=np.array([x,z])-a
 det=b[:,0]*c[:,1]-c[:,0]*b[:,1]
 good=np.abs(det)>1e-10
 det=det[good];p=p[good];b=b[good];c=c[good]
 first=(p[:,0]*c[:,1]-p[:,1]*c[:,0])/det
 second=(b[:,0]*p[:,1]-b[:,1]*p[:,0])/det
 hit=(first>=-1e-7)&(second>=-1e-7)&(first+second<=1+1e-7)
 ys=tris[good][:,:,1]
 return ys[hit,0]*(1-first[hit]-second[hit])+ys[hit,1]*first[hit]+ys[hit,2]*second[hit]
IN=.0254
cp='sandwich-ingredient-counter-60'; pp='sandwich-ingredient-pan'
c=mesh(cp);p=mesh(pp)
anchors=[k for k in meta(cp)['attachment_points'] if k['id'].startswith('pan-')]
assert len(anchors)==12
body=p.vertices[p.vertices[:,1]<-.0001]
assert np.max(abs(body[:,0]))<3.25*IN and np.max(abs(body[:,2]))<3.325*IN
assert p.bounds[1,0]>3.25*IN and p.bounds[1,2]>3.325*IN
assert abs(p.bounds[0,1]+3.25*IN)<1e-6
assert max(vertical_hits(p.triangles,.009,.006))<-.06, 'Pan cavity is not open'
for a in anchors:
 x,h,z=a['position'];assert abs(h-36*IN)<1e-6
 # Probe five points per well, inside the pan body's envelope.
 for i,j in [(0,0),(-2.75,-2.94),(-2.75,2.94),(2.75,-2.94),(2.75,2.94)]:
  hits=vertical_hits(c.triangles,x+i*IN,z+j*IN)
  hits=hits[hits<h+.12]
  assert len(hits) and max(hits)<h+p.bounds[0,1]-.004, ('body intersects counter',a)
 # Outermost lip of pan is over one of the support rails at each face.
 for i,j in [(-3.32,0),(3.32,0),(0,-3.43),(0,3.43)]:
  hits=vertical_hits(c.triangles,x+i*IN,z+j*IN)
  assert any(abs(t-h)<1e-5 for t in hits), ('missing rim support',a)
print('PASS: actual optimized GLBs have an open pan cavity and twelve supported wells, clear of the pan body.')
