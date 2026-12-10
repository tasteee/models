import json,struct,math
from pathlib import Path
import numpy as np
import trimesh
I=.0254
D=Path(__file__).resolve().parent
def meta(n):return json.loads((D/(n+'.metadata.json')).read_text())
def glb(n):
 p=D/(n+'.glb')
 if not p.exists():p=D/'github-binary'/p.name
 return p
def data(n):
 b=glb(n).read_bytes()
 return json.loads(b[20:20+struct.unpack_from('<I',b,12)[0]])
def mesh(n):
 return trimesh.load(glb(n),force='scene',process=False).to_geometry()
p='gas-roadside-price-pylon';mon='gas-roadside-price-monument'
pump='gas-canopy-pump-number-sign';badge='gas-swappable-fuel-grade-badge'
ice='gas-outdoor-bagged-ice-freezer'
for name,tag in [(p,'replaceable-price-face'),(mon,'replaceable-price-face'),(pump,'replaceable-pump-number'),(ice,'replaceable-ice-graphic')]:
 j=data(name)
 q=[i for i,m in enumerate(j['materials']) if m['name']==tag]
 assert len(q)==1
 mat=j['materials'][q[0]]
 assert mat['pbrMetallicRoughness']['baseColorTexture']['index'] in range(len(j['textures']))
 assert j.get('images') and all('bufferView' in im for im in j['images'])
 geo=[d for d in j['meshes'][0]['primitives'] if d['material']==q[0]]
 assert len(geo)==1 and 'TEXCOORD_0' in geo[0]['attributes']
 assert j['accessors'][geo[0]['indices']]['count']==(6 if name==ice else 12)
j=data(badge);q=[x for x in j['meshes'][0]['primitives'] if j['materials'][x['material']]['name']=='mustard-yellow']
assert len(q)==1 and 'TEXCOORD_0' in q[0]['attributes']
for name in (p,mon):
 coords=[q['position'] for q in meta(name)['attachment_points'] if q['id'].startswith('art-')]
 assert len(coords)==2 and np.allclose(np.array(coords[0])[:2],np.array(coords[1])[:2])
 assert math.isclose(coords[0][2],-coords[1][2],abs_tol=1e-8)
c='gas-propane-cylinder-cage';n='gas-separate-display-propane-cylinder'
coords=[np.array(z['position'])/I for z in meta(c)['attachment_points'] if z['id'].startswith('stock-')]
assert len(coords)==6
t=mesh(n).vertices/I
occupied=[]
for v in coords:
 a=(t+v).min(0);b=(t+v).max(0)
 assert -24.98<a[0]<b[0]<24.98 and -10.37<a[2]<b[2]<10.37
 assert b[1] < (26.40 if a[1]<5 else 49.80)
 assert any(abs(a[1]-u)<.0001 for u in (3.45,27.3))
 assert all(not np.all((a<d)&(u<b)) for u,d in occupied)
 occupied.append((a,b))
for name,x,y,z,r in json.loads((D/'storefront-layout.json').read_text()):
 assert {'low-poly','ChatGPT'} <= set(meta(name)['tags'])
 if name==pump:
  assert meta(name)['bounds']['min'][1] < 0 and abs(meta(name)['bounds']['max'][1]) <= 1e-6
print('PASS: embedded swappable graphics and UVs on four models, blank badge UVs, aligned sign faces, and six non-overlapping cylinder placements.')
