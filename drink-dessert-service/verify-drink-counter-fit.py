import json
from pathlib import Path
p=Path(__file__).resolve().parent
def m(x):return json.loads((p/(x+'.metadata.json')).read_text())
q=json.loads((p/'counter-layout.json').read_text())
boxes=[]
for slug,x,y,d in q:
 b=m(slug)['bounds']
 lo=[a/.0254+j for a,j in zip(b['min'],(x,y,d))]
 hi=[a/.0254+j for a,j in zip(b['max'],(x,y,d))]
 assert -48<=lo[0] and hi[0]<=48
 assert -14<=lo[2] and hi[2]<=14
 if 'carafe' not in slug:boxes.append((lo,hi))
b=m('service-coffee-brewer')
a=next(x['position'] for x in b['attachment_points'] if x['id']=='carafe-mount')
assert abs(a[1]/.0254-2.59)<.0001
car=m('service-coffee-carafe')
assert car['bounds']['max'][1] + a[1]<.0254*15.2
for i,(a,b) in enumerate(boxes):
 for c,d in boxes[i+1:]:
  assert not all(min(x,y)-max(w,z)>.001 for x,y,w,z in zip(b,d,a,c))
print('PASS: all props fit the counter layout, and the separate carafe fits the brewer.')
