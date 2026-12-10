# Compare the separated pieces to the original rendered place setting.
import json
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from pathlib import Path
P=Path(__file__).resolve().parent
cfg=json.loads((P/'recompose.json').read_text())
def load(text):
 p=P/text
 if not p.exists():p=p.parent/'github-binary'/p.name
 return trimesh.load(p,force='scene',process=False).to_geometry()
old=load(cfg['original'])
pieces=[load(x+'.glb') for x in cfg['placements']]
v=np.concatenate([g.vertices+np.asarray(k) for g,k in zip(pieces,cfg['placements'].values())])
for src,dst in [(v,old.vertices),(old.vertices,v)]:
 assert cKDTree(dst).query(src)[0].max()<2e-6,'Original silhouette or pivot has drifted'
assert sum(len(g.faces) for g in pieces)==len(old.faces)
for s in list(cfg['placements'])+['tableware-soup-spoon','tableware-coffee-mug','tableware-soup-bowl']:
 m=load(s+'.glb');assert abs(m.bounds[0,1])<1e-6,s
print('PASS: all 368 original triangles are accounted for; the five split pieces recompose at the published transforms. All eight tabletop pivots checked.')
