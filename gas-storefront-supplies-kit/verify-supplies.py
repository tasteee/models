from pathlib import Path
import json,struct
import numpy as np
import trimesh
I=.0254
D=Path(__file__).resolve().parent
def meta(n):return json.loads((D/(n+'.metadata.json')).read_text())
def model(n):
 p=D/(n+'.glb')
 return p if p.exists() else D/'github-binary'/p.name
def mesh(n):return trimesh.load(model(n),force='scene',process=False).to_geometry()
def gltf(n):
 b=model(n).read_bytes()
 return json.loads(b[20:20+struct.unpack_from('<I',b,12)[0]])
def points(n,prefix):return [np.array(q['position'])/I for q in meta(n)['attachment_points'] if q['id'].startswith(prefix)]
mac='gas-storefront-water-ice-refill-machine';jug='gas-refill-display-water-jug'
rack='gas-covered-firewood-rack';bundle='gas-separate-wrapped-firewood-bundle';funnel='gas-plastic-service-funnel'
coords=points(mac,'jug-mount');assert len(coords)==1
fits=[]
v=mesh(jug).vertices/I+coords[0]
a=v.min(0);b=v.max(0)
assert np.allclose(coords[0],[-15.5,27.74,.2],atol=.0001)
assert -25.95<a[0]<b[0]<-5.05 and -10.70<a[2]<b[2]<15.3
assert abs(a[1]-27.74)<.0001 and b[1]<49.60
for anchor in points(rack,'slot-'):
 q=mesh(bundle).vertices/I+anchor;a=q.min(0);b=q.max(0)
 assert -21.47<a[0]<b[0]<21.47 and -9.09<a[2]<b[2]<8.97
 assert b[1] < (21.84 if a[1]<10 else 45.34)
 assert abs(a[1]-anchor[1])<.0001
 for c,d in fits:assert not np.all((a<d)&(c<b))
 fits.append((a,b))
assert len(fits)==4
mesh_f=mesh(funnel)
for H,min_open in [(7.69,3.7),(.10,.40)]:
 lines=trimesh.intersections.mesh_plane(mesh_f,[0,1,0],[0,H*I,0])/I
 assert lines.size and np.min(np.linalg.norm(lines[:,:,[0,2]],axis=2))>min_open*.9
 assert not np.any(np.linalg.norm(lines.mean(axis=1)[:,[0,2]],axis=1)<min_open*.75)
for n,m in [(mac,'replaceable-water-ice-header'),('gas-windshield-washer-fluid-jug','replaceable-washer-fluid-label'),('gas-automotive-motor-oil-bottle','replaceable-motor-oil-label')]:
 j=gltf(n)
 ix=[i for i,t in enumerate(j['materials']) if t['name']==m]
 assert len(ix)==1 and j['materials'][ix[0]]['pbrMetallicRoughness']['baseColorTexture']['index']<len(j['textures'])
 assert any(q['material']==ix[0] and 'TEXCOORD_0' in q['attributes'] for q in j['meshes'][0]['primitives'])
for n,*rest in json.loads((D/'supply-layout.json').read_text()):assert {'low-poly','ChatGPT'}<=set(meta(n)['tags'])
print('PASS: jug clears the refill bay, all four bundles fit without overlap, the funnel is open top and bottom, and three plug-in label textures are embedded.')
