import json,math
from pathlib import Path
p=Path(__file__).resolve().parent
def m(x):return json.loads((p/(x+'.metadata.json')).read_text())
board=m('retail-display-pegboard');pegs=[x for x in board['attachment_points'] if x['id'].startswith('peg-')]
assert len(pegs)==24
h=m('retail-display-double-peg-hook');a,b=h['bounds']['min'],h['bounds']['max']
assert abs(a[2])<1e-6
for peg in pegs:
 x,y,z=peg['position'];assert math.isclose(z,.488*.0254,abs_tol=1e-6)
 assert board['bounds']['min'][0]<x+a[0]<x+b[0]<board['bounds']['max'][0]
 assert 0<y+a[1]<y+b[1]<board['bounds']['max'][1]
assert len({tuple(x['position']) for x in pegs})==24
print('PASS: the hook aligns to all 24 marked positions without extending past the pegboard edges.')
