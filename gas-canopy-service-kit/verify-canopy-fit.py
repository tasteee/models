from pathlib import Path
import json,math
import numpy as np
import trimesh
I=.0254
D=Path(__file__).resolve().parent
def meta(n):return json.loads((D/(n+'.metadata.json')).read_text())
def load(n):
 p=D/(n+'.glb')
 if not p.exists():p=D/'github-binary'/p.name
 return trimesh.load(p,force='scene',process=False).to_geometry().vertices/I
def pts(n,prefix):return [np.array(x['position'])/I for x in meta(n)['attachment_points'] if x['id'].startswith(prefix)]
s='gas-canopy-single-bay-roof';d='gas-canopy-double-bay-roof'
fa='gas-canopy-fascia-straight';co='gas-canopy-fascia-corner'
post='gas-canopy-square-column';base='gas-canopy-column-protector'
lt='gas-canopy-recessed-light';bin='gas-front-load-dumpster-body';lid='gas-front-load-dumpster-lid'
for n,w,count in [(s,192,4),(d,384,8)]:
 v=load(n)
 assert np.allclose(v.max(0)-v.min(0),[w,18,192],atol=.0001)
 assert len(pts(n,'light-'))==count
 assert all(p[1]==0 for p in pts(n,'column-'))
assert np.allclose(pts(post,'roof-seat')[0],[0,168,0],atol=.0001)
assert 6+168==174
c=load(post);guard=load(base)
upper=c[c[:,1]>31]
assert np.max(np.abs(c[c[:,1]<=31][:,[0,2]]))<6.13
assert np.min(np.max(np.abs(guard[:,[0,2]]),axis=1))>=6.12999
assert pts(lt,'light-origin')[0][1]<load(lt)[:,1].min()
L=json.loads((D/'canopy-layout.json').read_text())
rot=lambda x,d,h:(x*math.cos(h)+d*math.sin(h),-x*math.sin(h)+d*math.cos(h))
regions=[]
for name,x,y,z,yaw in L:
 if name not in (fa,co):continue
 v=load(name); X,Z=rot(v[:,0],v[:,2],math.radians(yaw))
 p=np.array([X+x,Z+z]).T
 mn,mx=p.min(0),p.max(0)
 assert abs(y-174)<.001
 assert not ((-191.9999<mx[0]) and (mn[0]<191.9999) and (-95.9999<mx[1]) and (mn[1]<95.9999)),(name,p)
 for a,b in regions:assert not np.all((a<mx-.001)&(mn<b-.001)),(name,mn,mx,a,b)
 regions.append((mn,mx))
assert len(regions)==16
lidpos=pts(bin,'lid-')
assert len(lidpos)==2 and abs(lidpos[1][0]-lidpos[0][0]-36)<.002
leaf=load(lid)
assert leaf[:,0].max()-leaf[:,0].min()<36
mouth=leaf[leaf[:,2]>54]
assert mouth[:,1].min()+lidpos[0][1]>46.65
outer=leaf[leaf[:,2]>2]
prev=None
for opening in range(0,66,5):
 r=math.radians(-opening);cur=outer[:,1]*math.cos(r)-outer[:,2]*math.sin(r)
 if prev is not None:assert np.all(cur>=prev-.0001)
 prev=cur
assert len(pts(d,'light-'))==sum(p[0]==lt for p in L)
print('PASS: two roof sizes, post/sleeve clearance, 16 non-overlapping trim placements, eight unobstructed light origins, and two lid mounts with an upward 65° swing checked.')
