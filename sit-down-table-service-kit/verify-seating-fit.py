# Check real triangles/mesh bounds from the optimized publication GLBs.
import json
from pathlib import Path
import numpy as np
import trimesh
P=Path(__file__).resolve().parent
IN=.0254
def get(s):
 p=P/(s+'.glb');return p if p.exists() else P/'github-binary'/(s+'.glb')
def mesh(s):
 m=trimesh.load(get(s),force='scene',process=False).to_geometry()
 m.merge_vertices()
 return m
def meta(s):return json.loads((P/(s+'.metadata.json')).read_text())
def components(m):return [r.bounds for r in m.split(only_watertight=False)]
def overlap(a,b,eps=.00025):
 return np.all(np.minimum(a[1],b[1])-np.maximum(a[0],b[0])>eps)
ts='table-service-two-top'; cs='table-service-ladderback-chair'; bs='table-service-corner-booth'; ps='table-service-place-setting'
t=mesh(ts);c=mesh(cs);b=mesh(bs);s=mesh(ps)
assert abs(t.bounds[1,1]-30*IN)<1e-6
chair=components(c);table=components(t)
assert len(chair)>=10 and len(table)>=5
for yaw in (1,-1):
 for pull in np.linspace(0,12,49):
  for cb in chair:
   r=cb*np.array([yaw,1,yaw]); bb=np.array([r.min(axis=0),r.max(axis=0)])+np.array([0,0,yaw*(-20-pull)*IN])
   assert not any(overlap(bb,q) for q in table),('blocked chair movement',yaw,pull,bb)
t_off=t.bounds+np.array([7*IN,0,7*IN])
for p in meta(bs)['collision']['colliders']:
 sz=np.array(p['dimensions']); cn=np.array(p['offset']);proxy=np.array([cn-sz/2,cn+sz/2])
 assert not overlap(t_off,proxy),'table crosses booth'
assert (t_off[0,0]-(-15.23*IN))>=7*IN
assert (t_off[0,2]-(-15.23*IN))>=9*IN
for k in (-1,1):
 pp=s.vertices*np.array([k,1,k])+[0,30*IN,k*6.15*IN]
 assert pp[:,0].min()>t.bounds[0,0] and pp[:,0].max()<t.bounds[1,0]
 assert pp[:,2].min()>t.bounds[0,2] and pp[:,2].max()<t.bounds[1,2]
print('PASS: two 12-inch chair pull-outs, the two-top/booth fit, and both place settings stay inside the table perimeter.')
