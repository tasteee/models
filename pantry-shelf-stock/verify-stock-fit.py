import json
from pathlib import Path
import itertools
P=Path(__file__).resolve().parent
placements=json.loads((P/'stock-layout.json').read_text())
heights=[3.95,16.95,30.95,44.95,58.95]
bounds=[]
for slug,x,y,z in placements:
 m=json.loads((P/(slug+'.metadata.json')).read_text())
 a,b=[[n/.0254 for n in m['bounds'][i]] for i in ('min','max')]
 lo=[a[0]+x,a[1]+y,a[2]+z];hi=[b[0]+x,b[1]+y,b[2]+z]
 step=heights.index(y)
 assert -24<lo[0] and hi[0]<24
 assert .55<lo[2] and hi[2]<(18 if step==0 else 14)
 assert step==4 or hi[1]<heights[step+1]-.95
 bounds.append((lo,hi))
for (a,b),(c,d) in itertools.combinations(bounds,2):
 assert not all(min(y,z)-max(x,w)>.001 for x,y,w,z in zip(a,b,c,d)),'overlapping placement'
print(f'PASS: {len(placements)} displayed items fit all five shelf tiers with no box overlap.')
