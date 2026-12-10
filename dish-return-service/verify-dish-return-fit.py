from pathlib import Path
import json
D=Path(__file__).resolve().parent
I=.0254
B=lambda k:json.loads((D/(k+'.metadata.json')).read_text())
layout=json.loads((D/'dish-return-layout.json').read_text())
unit=layout[0]
e=1e-4
boxes={}
for slug,x,h,y in layout:
 m=B(slug)
 mn,mx=[tuple(v/I+d for v,d in zip(m['bounds'][q],(x,h,y))) for q in ('min','max')]
 boxes.setdefault(slug,[]).append((mn,mx))
 if slug not in ('dish-return-swing-bin','dish-return-station'):
  is_tray='serving-tray' in slug
  w,d=(44,24) if is_tray else (46,26)
  assert unit[1]-w/2<=mn[0]<=mx[0]<=unit[1]+w/2,slug
  assert unit[3]-d/2<=mn[2]<=mx[2]<=unit[3]+d/2,slug
 for key in ('low-poly','ChatGPT'): assert key in m['tags']
assert all(abs(boxes[k][0][0][1]-34.76)<e for k in ('dish-return-plate-rack','dish-return-bus-tub'))
assert boxes['dish-return-bus-tub'][0][1][0]<boxes['dish-return-plate-rack'][0][0][0]
a,b=boxes['dish-return-serving-tray'];assert abs(a[0][1]-50.3)<e and b[0][1]>=a[1][1]-e
assert boxes['dish-return-station'][0][1][0]<boxes['dish-return-swing-bin'][0][0][0]
print('PASS: tub and rack rest fully within the lower counter without overlap; both trays fit the upper shelf.')
