"""Portable Blender 4.3+ humanoid armature and 3 original reusable locomotion clips."""
import math,bpy,json,struct
from pathlib import Path
from mathutils import Vector,Quaternion
BONE_PARENT={'hips':None,'spine':'hips','chest':'spine','neck':'chest','head':'neck'}
for side in ('L','R'):
 for long,par in [('clavicle','chest'),('upper_arm','clavicle'),('forearm','upper_arm'),('hand','forearm'),('thigh','hips'),('shin','thigh'),('foot','shin')]:
  BONE_PARENT[long+'.'+side]=par if par=='chest' or par=='hips' else par+'.'+side
CORE=tuple(BONE_PARENT)
def standard_joints(height=1.82, shoulder=.228, hip=.113, wrist=.96, arm_angle=0.0):
 """Canonical proportions, Blender meters, facing −Y. Shoulder/hip are half widths.
 Rest arms slope down/out by default to avoid overlapping the coat in idle.
 Returns each rest bone mapped to (head XYZ, tail XYZ). Override freely per silhouette.
 """
 z=height/1.82
 p={'hips':((0,0,.91*z),(0,0,1.05*z)), 'spine':((0,0,1.05*z),(0,0,1.24*z)),
 'chest':((0,0,1.24*z),(0,0,1.49*z)),'neck':((0,0,1.49*z),(0,-.004,1.58*z)),
 'head':((0,-.004,1.58*z),(0,-.009,height))}
 for side,s in [('L',1),('R',-1)]:
  sh=(s*shoulder,0,1.47*z); el=(s*(shoulder+.08),.010,1.17*z); wr=(s*(shoulder+.106),-.005,wrist); ha=(s*(shoulder+.116),-.016,wr[2]-.13*z)
  hp=(s*hip,0,.93*z);kp=(s*(hip+.010),-.015,.52*z);ap=(s*(hip+.019),.014,.095*z);tp=(ap[0],-.132,.050*z)
  p.update({f'clavicle.{side}':((0,0,1.45*z),sh),f'upper_arm.{side}':(sh,el),f'forearm.{side}':(el,wr),f'hand.{side}':(wr,ha),f'thigh.{side}':(hp,kp),f'shin.{side}':(kp,ap),f'foot.{side}':(ap,tp)})
 return p
def create_rig(joints=None,name='Humanoid_Rig',height=1.82):
 j=standard_joints(height) if joints is None else joints
 missing=set(CORE)-set(j)
 if missing:raise ValueError('Missing bones: '+','.join(sorted(missing)))
 d=bpy.data.armatures.new(name+'_Skeleton');o=bpy.data.objects.new(name,d)
 bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.objects.active=o;bpy.ops.object.select_all(action='DESELECT');o.select_set(True)
 bpy.ops.object.mode_set(mode='EDIT')
 for key,par in BONE_PARENT.items():
  b=d.edit_bones.new(key);b.head,b.tail=j[key]
  if par:b.parent=d.edit_bones[par]
  b.use_connect=False;b.use_deform=True
 bpy.ops.object.mode_set(mode='OBJECT')
 o.show_in_front=True;d.display_type='STICK';o['profile']='comanche-humanoid.v1';o['up']='Z';o['front']='-Y'
 for b in o.pose.bones:b.rotation_mode='QUATERNION'
 return o
def bind(obj,rig,weights):
 """Bind existing meshes; weights can be a bone name (rigid), vertex->dict,
 or list of dicts in vertex order. Positions remain in object coordinates.
 """
 if obj.type!='MESH':raise TypeError('Skin requires a mesh object')
 if isinstance(weights,str): weights=[{weights:1.0} for v in obj.data.vertices]
 elif isinstance(weights,dict):weights=[weights[i] for i in range(len(obj.data.vertices))]
 if len(weights)!=len(obj.data.vertices):raise ValueError('weights must cover every vertex')
 groups={}
 for i,w in enumerate(weights):
  w=sorted([(k,v) for k,v in w.items() if v>1e-8],key=lambda kv:-kv[1])[:4]
  if not w:raise ValueError(('Unweighted vertex',obj.name,i))
  total=sum(x[1] for x in w)
  for k,v in w:
   if k not in rig.data.bones:raise KeyError(k)
   if k not in groups:groups[k]=obj.vertex_groups.get(k) or obj.vertex_groups.new(name=k)
   groups[k].add([i],v/total,'REPLACE')
 m=obj.modifiers.new('Humanoid Skin','ARMATURE');m.object=rig;m.use_deform_preserve_volume=True
 # Scene-space identity armature keeps rest-space vertices exact.
 orig=obj.matrix_world.copy();obj.parent=rig;obj.matrix_world=orig
 return obj
def blend_between(obj,rig,lower,upper,z0,z1,space='WORLD'):
 def choose(v):
  z=(obj.matrix_world@v.co).z if space=='WORLD' else v.co.z
  f=max(0.0,min(1.0,(z-z0)/(z1-z0))); f=f*f*(3-2*f)
  return {lower:1-f,upper:f}
 return bind(obj,rig,[choose(v) for v in obj.data.vertices])
def add_locomotion(rig,style='civilian',fps=30):
 """Create 3 named nonoverlapping NLA clips. In-place, no root drift."""
 preset={'civilian':(1,1,1),'march':(.8,1.12,.80),'toy':(.91,1.10,.72),'elf':(1.22,1.2,1.14),'yeti':(.78,.84,1.14)}
 stride,arms,bob=preset.get(style,(1,1,1));sc=bpy.context.scene;sc.render.fps=fps
 ad=rig.animation_data_create(); acts={}; rest=rig.data.bones
 ax={}
 for b in rig.pose.bones:
  q=rest[b.name].matrix_local.to_quaternion().inverted();ax[b.name]=[q@Vector(v) for v in [(1,0,0),(0,1,0),(0,0,1)]]
 def ang(name,x=0,y=0,z=0):
  a,b,c=ax[name]; rig.pose.bones[name].rotation_quaternion=Quaternion(c,z)@Quaternion(b,y)@Quaternion(a,x)
 for name,last in [('Idle',60),('Walk',32),('Run',24)]:
  a=bpy.data.actions.new(name);ad.action=a;acts[name]=a
  for i in range(0,last+1,2):
   t=i/last*2*math.pi
   for b in rig.pose.bones:b.location=(0,0,0);b.rotation_quaternion=(1,0,0,0)
   action=name!='Idle'; running=name=='Run'
   # Pace loops start and end at the same pose; only a small vertical bob.
   lift=(.010 if not action else (.038 if running else .021))*bob*(.5-.5*math.cos(2*t if action else t))
   rig.pose.bones['hips'].location=rest['hips'].matrix_local.to_quaternion().inverted()@Vector((0,0,lift))
   ang('spine',.038 if not action else (.125 if running else .035),(.012 if not action else .053)*math.sin(t))
   ang('chest',.01,0,(-.018 if not action else -.095)*math.sin(t))
   ang('head',-.015,.04*math.sin(t),.028*math.cos(t))
   for side,s in [('L',1),('R',-1)]:
    phase=t+(0 if s==1 else math.pi)
    wave=math.sin(phase)
    if action:
     amp=(.63 if running else .43)*stride
     knee=max(0,math.cos(phase))*(1.00 if running else .55)*stride+.04
     ang('thigh.'+side,amp*wave)
     ang('shin.'+side,-knee)
     ang('foot.'+side,.30*knee-.20*wave)
     ang('upper_arm.'+side,-wave*(.68 if running else .42)*arms,.02*s)
     ang('forearm.'+side,(.66 if running else .17)+(.24 if running else .14)*(1+wave))
    else:
     ang('upper_arm.'+side,.045*wave,.025*s)
     ang('forearm.'+side,.09+.04*wave)
     ang('hand.'+side,.015*wave)
   for b in rig.pose.bones:b.keyframe_insert('rotation_quaternion',frame=i+1,group=b.name)
   rig.pose.bones['hips'].keyframe_insert('location',frame=i+1,group='hips')
  for f in a.fcurves:
   for k in f.keyframe_points:k.interpolation='LINEAR'
  ad.action=None
 for n,at in [('Idle',1),('Walk',83),('Run',130)]:
  tr=ad.nla_tracks.new();tr.name=n; strip=tr.strips.new(n,at,acts[n]);strip.extrapolation='NOTHING';strip.blend_type='REPLACE'
 sc.frame_start=1;sc.frame_end=154;sc.frame_set(1)
 return acts
def export_glb(path,rig,meshes=None):
 bpy.ops.object.select_all(action='DESELECT')
 rig.select_set(True)
 for o in (meshes if meshes is not None else tuple(rig.children)):o.select_set(True)
 bpy.context.view_layer.objects.active=rig
 bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_selection=True,export_yup=True,export_animations=True,export_animation_mode='NLA_TRACKS',export_skins=True,export_extras=True,export_anim_single_armature=True,export_force_sampling=True)
 flatten_skinned_roots(path)
 normalize_animation_times(path)

def flatten_skinned_roots(path):
 """Keep identity rig and its skinned geometry as peers (validator portability).
 Does not change the local matrices, bone ordering, inverse bind matrices,
 animation targets or the binary buffer. Only used with an identity scene rig.
 """
 path=Path(path);data=path.read_bytes();n=struct.unpack_from('<I',data,12)[0]
 j=json.loads(data[20:20+n]);nodes=j['nodes'];change=0
 for scene in j['scenes']:
  for idx in tuple(scene.get('nodes',[])):
   parent=nodes[idx];kid=parent.get('children',[])
   if not parent.get('name','').startswith('Humanoid_Rig'):continue
   assert not any(k in parent for k in ('matrix','translation','rotation','scale')),parent
   promote=[c for c in kid if 'skin' in nodes[c]]
   if promote:
    parent['children']=[c for c in kid if c not in promote]
    scene['nodes']+=promote;change+=len(promote)
 if change:
  b=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode()
  b+=b' '*((-len(b))%4)
  tail=data[20+n:]
  path.write_bytes(data[:8]+struct.pack('<III',20+len(b)+len(tail),len(b),0x4e4f534a)+b+tail)
 return change

def normalize_animation_times(path):
 """Make each extracted clip start at zero; Blender NLA otherwise preserves scene offsets."""
 path=Path(path);data=path.read_bytes();n=struct.unpack_from('<I',data,12)[0]
 j=json.loads(data[20:20+n]);source=bytearray(data[28+n:]);cache={}
 for a in j.get('animations',[]):
  samplers=a['samplers']; base=min(j['accessors'][s['input']]['min'][0] for s in samplers)
  if abs(base)<1e-7:continue
  for s in samplers:
   i=s['input'];key=(i,base)
   if key not in cache:
    old=j['accessors'][i]; bv=j['bufferViews'][old['bufferView']]
    assert old['componentType']==5126 and old['type']=='SCALAR' and 'sparse' not in old
    stride=bv.get('byteStride',4);start=bv.get('byteOffset',0)+old.get('byteOffset',0)
    vals=[max(0.,struct.unpack_from('<f',source,start+k*stride)[0]-base) for k in range(old['count'])]; vals=[0. if v<1e-6 else v for v in vals]
    source.extend(b'\0'*((-len(source))%4));off=len(source)
    source.extend(struct.pack('<'+'f'*len(vals),*vals))
    newview=len(j['bufferViews']);j['bufferViews'].append(dict(buffer=0,byteOffset=off,byteLength=len(vals)*4))
    acc={**old,'bufferView':newview,'byteOffset':0,'min':[min(vals)],'max':[max(vals)]}
    cache[key]=len(j['accessors']);j['accessors'].append(acc)
   s['input']=cache[key]
 if cache:
  j['buffers'][0]['byteLength']=len(source)
  raw=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();raw+=b' '*((-len(raw))%4)
  source.extend(b'\0'*((-len(source))%4))
  path.write_bytes(data[:8]+struct.pack('<III',28+len(raw)+len(source),len(raw),0x4e4f534a)+raw+struct.pack('<II',len(source),0x004e4942)+source)
 return len(cache)
