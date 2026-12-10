import json,math
from pathlib import Path
import numpy as np
import trimesh
I=.0254
P=Path(__file__).resolve().parent
def m(n):return json.loads((P/(n+'.metadata.json')).read_text())
def g(n):
 p=P/(n+'.glb')
 if not p.exists():p=P/'github-binary'/p.name
 return trimesh.load(p,force='scene',process=False).to_geometry()
layout=json.loads((P/'tools-layout.json').read_text())
assert len(layout)==8
boxes=[]
for n,x,y,z,yaw in layout:
 row=m(n); model=g(n)
 tx,ty,tz=np.transpose(model.vertices/I)
 h=math.radians(yaw);c,s=math.cos(h),math.sin(h)
 v=np.array([c*tx+s*tz+x,ty+y,-s*tx+c*tz+z]).T
 a,b=v.min(0),v.max(0)
 assert abs(a[1]-y)<.08,n
 ext=(-22,22,-9.5,1.5) if y>0 else (-23,23,-10,15)
 assert ext[0]<=a[0]<=b[0]<=ext[1] and ext[2]<=a[2]<=b[2]<=ext[3],(n,a,b)
 for other,u,w,level in boxes:
  if level==y:assert not np.all((a<w-.025)&(u<b-.025)),(other,n,a,b,u,w)
 boxes.append((n,a,b,y))
 points={t['id']:np.array(t['position']) for t in row['attachment_points']}
 assert 'grip' in points
 box=row['bounds']
 assert np.all(points['grip']>=box['min']) and np.all(points['grip']<=box['max'])
 assert {'low-poly','ChatGPT'}<=set(row['tags'])
d=m('hardware-cordless-drill-driver');i=m('hardware-cordless-impact-driver')
assert d['dimensions']['depth']>i['dimensions']['depth']+I
# Verify clearance through the two wrench jaws and the hammer claw at the outer end,
# using the triangle/plane section rather than just comparing an overall bounding box.
w=g('hardware-adjustable-wrench')
lines=trimesh.intersections.mesh_plane(w,[0,0,1],[0,0,4.3*I])/I
assert not ((lines[:,:,0].min(1)<.40)&(lines[:,:,0].max(1)>-.40)).any()
h=g('hardware-claw-hammer')
lines=trimesh.intersections.mesh_plane(h,[1,0,0],[-2.7*I,0,0])/I
assert lines.size
assert not ((lines[:,:,2].min(1)<4.89)&(lines[:,:,2].max(1)>4.89)).any()
print('PASS: all eight tools rest inside their display zones without overlap; all eight grip anchors, wrench jaw gap, and split claw checked.')
