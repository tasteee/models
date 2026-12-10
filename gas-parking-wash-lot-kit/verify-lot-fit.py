from pathlib import Path
import json,struct
import numpy as np
import trimesh
P=Path(__file__).resolve().parent
I=.0254
def m(n):return json.loads((P/(n+'.metadata.json')).read_text())
def gp(n):
 p=P/(n+'.glb')
 return p if p.exists() else P/'github-binary'/p.name
def v(n):return trimesh.load(gp(n),force='scene',process=False).to_geometry()
def g(n):
 d=gp(n).read_bytes()
 return json.loads(d[20:20+struct.unpack_from('<I',d,12)[0]])
L=json.loads((P/'lot-layout.json').read_text());assert len(L)==13
bounds=[]
site=224
for n,x,y,d,angle in L:
 t=m(n)
 assert {'low-poly','ChatGPT'}<=set(t['tags'])
 if 'marking' in n:
  vs=v(n).vertices/I
  assert vs[:,1].max()<=.041 and vs[:,1].min()>=.011
  assert t['collision']['type']=='none'
  a,b=(vs+np.array([x,y,d])).min(0),(vs+np.array([x,y,d])).max(0)
  assert a[0]>-208 and b[0]<208 and a[2]>-130 and b[2]<=181.00001
  assert all(not np.all((a<p)&(q<b)) for q,p in bounds)
  bounds.append((a,b))
for n,tag in [('lot-wash-bay-entry-sign','wash-entry'),('lot-wash-bay-exit-sign','wash-exit'),('lot-air-water-service-pedestal','air-water'),('lot-car-vacuum-with-bin','vacuum'),('lot-wash-bay-pay-station','wash-pay')]:
 j=g(n)
 mats=[m0 for m0 in j['materials'] if m0['name']==('replaceable-'+tag+'-art')]
 assert len(mats)==1
 assert mats[0]['pbrMetallicRoughness']['baseColorTexture']['index'] in range(len(j['textures']))
 assert all('bufferView' in im for im in j['images'])
st=v('lot-storm-drain-flat-grate')
c=trimesh.intersections.mesh_plane(st,[0,1,0],[0,-.15*I,0])/I
assert len(c)>15 and np.all(abs(c[:,:,1]+.15)<.001)
# A probe plane through the central gap must not intersect a grate bar away from the frame.
gaps=trimesh.intersections.mesh_plane(st,[1,0,0],[1.1*I,0,0])/I
assert not np.any((gaps[:,:,1]>-.55)&(np.abs(gaps[:,:,2])<8.25))
h=m('lot-wall-wash-hose-hanger')
assert h['placement']['surfaces']==['wall'] and abs(h['bounds']['min'][2])<1e-6
print('PASS: four non-overlapping flat markings; five embedded graphics; open storm grate and flush wall-hose mount checked.')
