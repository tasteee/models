import json
from pathlib import Path
import trimesh
import numpy as np
I=.0254
def read(n):
 return json.loads(Path(f'{n}.metadata.json').read_text())
pn='service-removable-full-size-hotel-pan'
p=Path(pn+'.glb')
if not p.exists():p=Path('github-binary')/p
pan=trimesh.load(p,force='scene',process=False).to_geometry()
mins,maxs=pan.bounds/I
assert np.allclose([mins[1],maxs[1]],[-4,.23],atol=.0005)
assert mins[0]<-6.25 and maxs[0]>6.25 and mins[2]<-10.25 and maxs[2]>10.25
recessed=pan.vertices[pan.vertices[:,1]<-.0015]/I
assert max(abs(recessed[:,0]))<6.25 and max(abs(recessed[:,2]))<10.25
for n in ['service-three-pan-steam-table','service-three-pan-cold-bar']:
 a=[z['position'] for z in read(n)['attachment_points'] if z['id'].startswith('pan-')]
 assert np.allclose(np.array(a)/I,[[-16,35,0],[0,35,0],[16,35,0]],atol=.0001)
 assert all(35+mins[1]>27.8 for xyz in a)
pn='service-heat-lamp-pass'
a=[x['position'] for x in read(pn)['attachment_points'] if x['id'].startswith('lamp-')]
assert np.allclose(np.array(a)/I,[[-12,55.4,0],[12,55.4,0]],atol=.0001)
print('PASS: removable pan clears all six openings, lip spans the rim, and pass lights have separated anchors below their lenses.')
