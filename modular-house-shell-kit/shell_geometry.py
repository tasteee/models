"""Clean, resizable Blender meshes for a quarter-inch grid House Shell Kit."""
from mathutils import Vector
import bpy

TICK=.00635
def derive(spec):
 keys={'W':'widthTicks','D':'depthTicks','H':'wallHeightTicks','T':'wallThicknessTicks',
       'slab_t':'floorThicknessTicks','ceil_t':'ceilingThicknessTicks','over':'overhangTicks',
       'rise':'riseTicks','roof_t':'roofThicknessTicks'}
 for k in keys.values():
  if type(spec.get(k)) is not int or spec[k]<=0: raise ValueError(f'{k} must be a positive integer tick count')
 c={k:spec[v]*TICK for k,v in keys.items()}
 if spec['widthTicks']%2:raise ValueError('Use an even width tick count so the ridge stays on-grid.')
 if min(c['W'],c['D'])<=2*c['T']:raise ValueError('Walls leave no interior.')
 slope=2*c['rise']/c['W']
 if not .25-1e-9<=slope<=1.0+1e-9:raise ValueError('Supported roof pitch: 3:12 through 12:12.')
 if c['ceil_t']>c['T']*slope+1e-9:raise ValueError('Ceiling thickness reaches through the roof near its edge; reduce it or increase roof pitch.')
 if c['H']<=c['over']*slope:raise ValueError('The roof overhang reaches grade.')
 side={x:[] for x in ('front','back','left','right')};ids=set()
 for o in spec.get('openings',[]):
  if o['side'] not in side or o['id'] in ids:raise ValueError('Unknown wall side or duplicate opening ID.')
  ids.add(o['id']);fields=[o[s] for s in ('offsetTicks','widthTicks','sillTicks','heightTicks')]
  if any(type(i) is not int for i in fields):raise ValueError('Opening dimensions must be integer ticks.')
  a,b,z,h=fields;limit=spec['widthTicks'] if o['side'] in ('front','back') else spec['depthTicks']-2*spec['wallThicknessTicks']
  if min(a,b,h)<=0 or z<0 or a+b>=limit or z+h>=spec['wallHeightTicks']:raise ValueError(f'{o["id"]}: opening would break the panel bounds.')
  for x,xx,y,yy,_ in side[o['side']]:
   if a*TICK<xx and (a+b)*TICK>x and z*TICK<yy and (z+h)*TICK>y:raise ValueError('Openings overlap.')
  side[o['side']].append((a*TICK,(a+b)*TICK,z*TICK,(z+h)*TICK,o['id']))
 c['openings']=side;c['wallFinish']=spec.get('wallFinish','siding');c['floorFinish']=spec.get('floorFinish','floor')
 return c

def mesh_factory(mats):
 def mesh(name,verts,faces,face_mats):
  d=bpy.data.meshes.new(name);d.from_pydata(verts,[],faces);d.update()
  obj=bpy.data.objects.new(name,d);bpy.context.scene.collection.objects.link(obj)
  face_mats=[face_mats]*len(faces) if isinstance(face_mats,str) else face_mats
  slots=list(dict.fromkeys(face_mats))
  for m in slots:d.materials.append(mats[m])
  uv=d.uv_layers.new(name='Meters / 1 UV unit = 1 m')
  for face in d.polygons:
   face.material_index=slots.index(face_mats[face.index])
   n=face.normal
   if abs(n.z)>.75:
    # For sloped roofing use real surface distance along downhill/uphill, with
    # a continuous datum at the ridge and no dependence on individual panel size.
    if abs(n.x)>.05 and abs(n.y)<.05:
     hyp=(1+(n.x/n.z)**2)**.5
     axes=lambda v:(v.y,v.x*hyp)
    else: axes=lambda v:(v.x,v.y)
   elif abs(n.x)>abs(n.y):axes=lambda v:(v.y,v.z)
   else:axes=lambda v:(v.x,v.z)
   for li in face.loop_indices:uv.data[li].uv=axes(d.vertices[d.loops[li].vertex_index].co)
  return obj
 return mesh

def cuboid(mesh,name,lo,hi,materials):
 x,y,z=lo;u,v,w=hi
 verts=[(x,y,z),(u,y,z),(u,v,z),(x,v,z),(x,y,w),(u,y,w),(u,v,w),(x,v,w)]
 faces=[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]
 return mesh(name,verts,faces,materials)

def make_wall(mesh,name,side,c,opens=None,omit_end_caps=True,face_finish=None):
 """Build one clean boundary mesh. No inside faces between solid cells."""
 W,D,H,T=(c[k] for k in ('W','D','H','T'))
 opens=c['openings'][side] if opens is None else opens
 L=W if side in ('front','back') else D-2*T
 X=sorted(set([0,L]+([T,L-T] if omit_end_caps and side in ('front','back') else [])+[p for a,b,_,__,k in opens for p in(a,b)]))
 Z=sorted(set([0,H]+[p for _,__,a,b,k in opens for p in(a,b)]))
 def world(u,v,z):return {'front':(u,v,z),'back':(u,D-v,z),'left':(v,T+u,z),'right':(W-v,T+u,z)}[side]
 invert=side in ('back','left')
 inside={(i,j) for i,(a,b) in enumerate(zip(X,X[1:])) for j,(h,k) in enumerate(zip(Z,Z[1:]))
           if not any(l<(a+b)/2<r and s<(h+k)/2<t for l,r,s,t,_ in opens)}
 verts=[];table={};faces=[];fm=[]
 def emit(face,mat):
  if invert:face=list(reversed(face))
  f=[]
  for p in face:
   q=world(*p)
   if q not in table:table[q]=len(verts);verts.append(q)
   f.append(table[q])
  faces.append(f);fm.append(mat)
 for i,j in sorted(inside):
  u,v=X[i:i+2];a,b=Z[j:j+2]
  emit([(u,0,a),(v,0,a),(v,0,b),(u,0,b)],face_finish or c['wallFinish'])
  if not (omit_end_caps and side in ('front','back') and (v<=T+1e-9 or u>=L-T-1e-9)):emit([(u,T,b),(v,T,b),(v,T,a),(u,T,a)],'interior')
  # Front/back own corner volumes; side wall edges only abut those volumes.
  drop_left=omit_end_caps and side in ('left','right') and i==0
  drop_right=omit_end_caps and side in ('left','right') and i==len(X)-2
  if (i-1,j) not in inside and not drop_left:emit([(u,0,a),(u,0,b),(u,T,b),(u,T,a)],'edge')
  if (i+1,j) not in inside and not drop_right:emit([(v,T,a),(v,T,b),(v,0,b),(v,0,a)],'edge')
  if (i,j-1) not in inside:emit([(u,T,a),(v,T,a),(v,0,a),(u,0,a)],'edge')
  if (i,j+1) not in inside:emit([(u,0,b),(v,0,b),(v,T,b),(u,T,b)],'edge')
 # Hide the inside corner's coincident section of front/back inner face by
 # only building those cells in the first place (using vertical slab trim function below).
 return mesh(name,verts,faces,fm)
