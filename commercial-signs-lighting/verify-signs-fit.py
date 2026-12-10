from pathlib import Path
import json,numpy as np
I=.0254
P=Path(__file__).resolve().parent
def m(name):return json.loads((P/(name+'.metadata.json')).read_text())
layout=json.loads((P/'signs-layout.json').read_text())
boxes=[]
for name,x,y,z in layout:
 s=m(name)
 a,b=[np.array(s['bounds'][k])/I+(x,y,z) for k in ('min','max')]
 assert a[1]>=0
 for n,c,d in boxes:assert not np.all((a<d-.02)&(c<b-.02)),(n,name)
 boxes.append((name,a,b))
 if 'ceiling' in s['placement']['surfaces']:
  assert abs(b[1]-95.2)<.02,(name,b)
 if 'troffer' in name or 'pendant' in name:
  lights=[t['position'] for t in s['attachment_points'] if t['id'].startswith('downlight')]
  assert len(lights)==(2 if 'troffer' in name else 1)
  assert all(t[1]<s['bounds']['min'][1] for t in lights)
 assert {'low-poly','ChatGPT'}<=set(s['tags'])
print('PASS: mounted props do not overlap; lamps and blade touch the ceiling datum, and all three game-light anchors clear their fixtures.')
