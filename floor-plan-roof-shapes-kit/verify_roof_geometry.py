from collections import Counter
from math import isclose,sqrt,hypot
from itertools import pairwise
from roof_geometry import shed_roof,hip_roof,cross_gable_roof,valley_flashing

def verify_shell(r):
 v=r['verts'];fs=r['faces'];adj=Counter()
 use=set();normals={}
 for f,m in zip(fs,r['materials']):
  assert len(set(f))>=3
  use.update(f)
  for a,b in pairwise(list(f)+[f[0]]):adj[(a,b)]+=1
  a,b,c=(v[j] for j in f[:3])
  u=[y-x for x,y in zip(a,b)];w=[y-x for x,y in zip(a,c)]
  n=(u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0])
  assert sum(i*i for i in n)>1e-12,(a,b,c)
  if m=='roof':assert n[2]>1e-10
  if m=='roof-under':assert n[2]<-1e-10
  can=tuple(sorted(f));assert can not in normals
  normals[can]=n
 assert len(use)==len(v)
 assert all(q==1 and adj[b,a]==1 for (a,b),q in adj.items()),'closed oriented caps and exactly two faces per edge'
 return sum(len(f)-2 for f in fs)

def top_area(r):
 area=0
 for f,m in zip(r['faces'],r['materials']):
  if m!='roof':continue
  p=[r['verts'][k] for k in f]
  area+=sum(a[0]*b[1]-b[0]*a[1] for a,b in pairwise(p+p[:1]))*.5
 return area

def fit():
 p=[shed_roof(144,120),hip_roof(288,216),hip_roof(144,144)]
 u=cross_gable_roof(288,216,120,144)
 liners=[valley_flashing(u,0),valley_flashing(u,1)]
 assert [top_area(s) for s in p]==[168*144,312*240,168*168]
 footprint=312*240+144*144
 assert top_area(u)==footprint,(top_area(u),footprint)
 assert u['valleys']==[[(156,228,101),(228,156,125)],[(300,228,101),(228,156,125)]]
 roof_edges=Counter()
 for f,m in zip(u['faces'],u['materials']):
  if m=='roof':
   for x,y in pairwise(list(f)+[f[0]]):roof_edges[tuple(sorted((u['verts'][x],u['verts'][y])))]+=1
 for edge in u['valleys']:assert roof_edges[tuple(sorted(edge))]==2,'actual complete top seam shared by two triangles'
 for L in liners:
  for x,y,z in L['verts']:assert z>u['top_height'](x,y)+.15999
 for xs,yy,zs in [(0,0,105),(150,108,141),(228,10,108+1/3),(228,360,125),(168,216,105)]:
  assert isclose(u['top_height'](xs,yy),zs,abs_tol=1e-7),(xs,yy,u['top_height'](xs,yy),zs)
 # Distinct dimensions, changing pitch and overhang, rotated hips, and largest supported wing.
 varied=[shed_roof(123,179,96,5/12,18,4),hip_roof(121,170,98,5/12,0,4),hip_roof(180,180,99,3/12,18,4),
         cross_gable_roof(256,203,106,185,97,5/12,18,5),cross_gable_roof(340,216,216,102,104,3/12,0,5)]
 assert all(verify_shell(g) for g in varied)
 return dict(nominal_faces=[verify_shell(g) for g in p+[u]+liners],varying_footprints_and_pitches_passed=len(varied),
             roof_top_projected_union_area_sq_in=footprint,valley_endpoints_inches=u['valleys'],each_valley_has_two_triangles=True,skin_thickness_inches=6)
if __name__=='__main__':
 print(fit())
