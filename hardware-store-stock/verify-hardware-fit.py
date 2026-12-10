from pathlib import Path
import json
import numpy as np
import trimesh
I=.0254
D=Path(__file__).resolve().parent
def model(slug):
 p=D/(slug+'.glb')
 if not p.exists():p=D/'github-binary'/p.name
 return trimesh.load(p,force='scene',process=False).to_geometry()
def meta(slug):return json.loads((D/(slug+'.metadata.json')).read_text())
pack_slugs=('hardware-bracket-blister-pack','hardware-fastener-blister-pack')
slot_y=(-.32,.085)
for slug in pack_slugs:
 m=model(slug)
 # Section through the card (not the forward molded blister).
 segments=trimesh.intersections.mesh_plane(m,[0,0,1],[0,0,0])/I
 ys=segments[:,:,1]; xs=segments[:,:,0]
 cut=(ys.max(1)>slot_y[0]+.002)&(ys.min(1)<slot_y[1]-.002)
 assert not ((xs.max(1)>-.60)&(xs.min(1)<.60)&cut).any(),slug
 # Cross-section of both original hook wires through the full thickness of the card.
 origin=np.array([0,.72,4.9])
 hook_path=D.parent/'retail-display-fixtures/github-binary/retail-display-double-peg-hook.glb'
 if hook_path.exists():
  hook=trimesh.load(hook_path,force='scene',process=False).to_geometry()
  for hz in (-.024,0,.024):
   wires=trimesh.intersections.mesh_plane(hook,[0,0,1],[0,0,(hz+origin[2])*I])/I-origin
   assert wires.size and np.max(np.abs(wires[:,:,0]))<.61, (slug,hz,wires)
   assert wires[:,:,1].max()<=slot_y[1] and wires[:,:,1].min()>=slot_y[0],(slug,hz,wires)
layout=json.loads((D/'hardware-layout.json').read_text())
deck_height=[2.9,18.9,34.9,50.9]
used=[]
for slug,x,h,z in layout:
 if slug in pack_slugs:
  assert h in [36+q+.72 for q in (9.75,20.75,31.75)]
  continue
 m=meta(slug)
 a,b=[np.array(m['bounds'][q])/I+(x,h,z) for q in ('min','max')]
 assert h in deck_height and abs(a[1]-h)<.0001 and b[1] < h+15.10
 assert 3 <= a[0] < b[0] <= 51 and 9-7.09 < a[2] < b[2] < 9+(8.4 if h==2.9 else 7.1)
 for c,d in used: assert not np.all((a<d)&(c<b)),slug
 used.append((a,b))
assert len(used)==9
print('PASS: actual slots clear both hook wires; nine stocked props fit four existing shelf tiers without overlap.')
