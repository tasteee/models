from pathlib import Path
import json,math
import numpy as np
import trimesh
I=.0254
D=Path(__file__).resolve().parent
def m(n):return json.loads((D/(n+'.metadata.json')).read_text())
def g(n):
 p=D/(n+'.glb')
 if not p.exists():p=D/'github-binary'/p.name
 return trimesh.load(p,force='scene',process=False).to_geometry()
island='gas-pump-island-straight-8ft'
ends=['gas-pump-island-round-end','gas-pump-island-square-end']
mm=g(island).vertices/I
expected={(0,-21),(0,21),(4.2,-21),(4.2,21),(6,-19.4),(6,19.4)}
def section(v,x):
 return {tuple(np.round(p[1:],3)) for p in v if abs(p[0]-x)<1e-4}
for x in (-48,48):assert section(mm,x)==expected
for n in ends:
 v=g(n).vertices/I
 assert section(v,0)==expected,(n,section(v,0))
 assert v[:,0].min()>-.0001 and v[:,0].max()>11.5
L=json.loads((D/'forecourt-layout.json').read_text())
boxes={}
for n,x,y,z,ang in L:
 v=g(n).vertices/I
 c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
 X,Y,Z=v.T
 q=np.vstack((X*c+Z*s+x,Y+y,-X*s+Z*c+z)).T
 a,b=q.min(0),q.max(0)
 assert abs(a[1]-y)<.005,n
 boxes.setdefault(n,[]).append((a,b))
 assert {'low-poly','ChatGPT'}<=set(m(n)['tags'])
 if y==6 and 'island' not in n:
  assert -21<=a[2] and b[2]<=21,n
  assert a[0]>=-96 and b[0]<=96,n
assert abs(boxes[island][0][1][0]-boxes[island][1][0][0])<1e-5
for end,x,ix in [(ends[0],96,0),(ends[1],-96,1)]:assert abs(boxes[end][0][ix][0]-x)<1e-5
bucket='gas-squeegee-service-bucket';tool='gas-removable-station-squeegee'
b=m(bucket)
a=next(x['position'] for x in b['attachment_points'] if x['id']=='squeegee-stow')
bp=np.array(next(x[1:4] for x in L if x[0]==bucket))
sp=np.array(next(x[1:4] for x in L if x[0]==tool))
assert np.allclose(bp+np.array(a)/I,sp,atol=.0001)
active=[(n,a,b) for n,seq in boxes.items() if ('pump' in n and 'island' not in n) or ('bin' in n) or ('bucket' in n) for a,b in seq]
for j,(n,a,b) in enumerate(active):
 for k,c,d in active[j+1:]:assert not np.all((a<d-.02)&(c<b-.02)),(n,k,a,b,c,d)
print('PASS: both end caps and both straight ends share one exact mating profile; pump/accessory bounds and squeegee socket fit the two-pump layout.')
