from pathlib import Path
import json, numpy as np
I=.0254
P=Path(__file__).resolve().parent
def m(sl):return json.loads((P/(sl+'.metadata.json')).read_text())
L=json.loads((P/'utility-layout.json').read_text())
rack='utility-epoxy-wire-shelving'
cart='utility-two-shelf-stock-cart'
crate='utility-lattice-milk-crate'
platforms={}
for sl,x,h,z in L[:3]:
 if sl in (rack,cart):
  anchors=[q['position'][1]/I for q in m(sl)['attachment_points'] if q['id'].startswith(('deck-','shelf-'))]
  platforms[sl]=(x,z,anchors)
seen=[]
for sl,x,h,z in L[3:]:
 assert sl==crate
 a,b=[np.array(m(sl)['bounds'][k])/I+(x,h,z) for k in ('min','max')]
 parent=rack if x<15 else cart
 xx,zz,anchors=platforms[parent]
 assert any(abs(q-a[1])<.00005 for q in anchors)
 X,Z=(20,9) if parent==rack else (15.0,9.15)
 assert xx-X < a[0] <= b[0] < xx+X and zz-Z < a[2] <= b[2] < zz+Z
 assert all(not np.all((a<d)&(c<b)) for c,d in seen)
 seen.append((a,b))
assert len(seen)==6
for n in (cart,rack):
 assert abs(m(n)['bounds']['min'][1])<1e-6
print('PASS: six crates rest flush within the real cart and rack cargo surfaces without overlap.')
