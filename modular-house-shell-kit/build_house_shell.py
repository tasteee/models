"""Run: blender -b --python build_house_shell.py -- --preset presets/sage-cottage.json.
Add --release for the full library and previews. Run from any directory."""
from pathlib import Path
import argparse,math,json,sys
ROOT=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT))
import bpy
from mathutils import Vector
from shell_geometry import TICK,derive,mesh_factory,cuboid,make_wall
from roof_system import build_roof
from finishes import create_materials

OUT=ROOT/'01-house-shell';BIN=OUT/'github-binary';FIX=ROOT/'room-fixtures';BIN.mkdir(parents=True,exist_ok=True);FIX.mkdir(exist_ok=True)
def init():
 bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
 s.unit_settings.system='METRIC';return s
def box(f,name,x0,x1,y0,y1,z0,z1,material):
 return cuboid(f,name,(x0,y0,z0),(x1,y1,z1),material)
def setup(argspec,label,root_name='Shell'):
 c=derive(argspec);W,D,H,T=(c[k] for k in ('W','D','H','T'))
 mats=create_materials(ROOT)
 for k,rgb in {'glass-context':(.14,.30,.31),'yard-context':(.38,.40,.26),'step-context':(.54,.47,.38),'door-context':(.25,.34,.30),'terrain-context':(.29,.31,.21),'lamp-context':(.95,.73,.43),'metal-context':(.16,.19,.20)}.items():
  m=bpy.data.materials.new(k);m.diffuse_color=(*rgb,1);m.use_nodes=True;n=m.node_tree.nodes.get('Principled BSDF');n.inputs['Base Color'].default_value=(*rgb,1);n.inputs['Roughness'].default_value=.7;mats[k]=m
 f=mesh_factory(mats);f.label=label
 grouping={}
 for side in c['openings']:grouping['wall-'+side]=[make_wall(f,'Wall '+side.title(),side,c)]
 grouping['floor']=[box(f,'Floor slab / top & underside finishes',0,W,0,D,-c['slab_t'],0,['ceiling','slab-edge','slab-edge','slab-edge','slab-edge',c['floorFinish']])]
 grouping['ceiling']=[box(f,'Standalone flat ceiling / exposed underside',T,W-T,T,D-T,H,H+c['ceil_t'],['ceiling','edge','edge','edge','edge','roof-under'])]
 def roof_mesh(name,vs,fs,ms):
  if name.startswith('Gable'):ms=[c['wallFinish'] if k=='siding' else k for k in ms]
  return f(name,vs,fs,ms)
 for key,objs in build_roof(c,roof_mesh,mats).items():
  if key in ('roof','soffit','fascia'):
   for handed,obj in zip(('left','right'),objs):grouping[f'{key}-{handed}']=[obj]
  elif key in ('gable','rake'):
   for end,obj in zip(('front','back'),objs):grouping[f'{key}-{end}']=[obj]
  else:grouping[key]=objs
 return c,mats,f,grouping

def glb(path,objs,anchors=None,datum=(0,0,0)):
 bpy.ops.object.select_all(action='DESELECT')
 delta=Vector(datum);moves={}
 for o in objs:
  moves[o]=o.location.copy();o.location-=delta;o.select_set(True)
 mods=[]
 for obj in objs:
  if any(len(f.vertices)>4 for f in obj.data.polygons):
   mods.append((obj,obj.modifiers.new('Export triangulation','TRIANGULATE')))
 nodes=[]
 for name,p in (anchors or {}).items():
  n=bpy.data.objects.new(name,None);bpy.context.scene.collection.objects.link(n);n.location=Vector(p)-delta;n.select_set(True);nodes.append(n)
 bpy.ops.export_scene.gltf(filepath=str(path),use_selection=True,export_apply=True,export_format='GLB',export_yup=True,export_tangents=True,export_extras=True,export_image_format='AUTO')
 for obj,mod in mods:obj.modifiers.remove(mod)
 for o in objs:o.location=moves[o]
 for n in nodes:bpy.data.objects.remove(n,do_unlink=True)

def flatten(groups):return [o for objs in groups.values() for o in objs]

def closest(name,table):
 for key in table:
  if key==name:return table[key]
 raise KeyError((name,list(table)))

def style(s,world=.44,render='CYCLES'):
 s.render.engine=render;s.render.resolution_x=1340;s.render.resolution_y=1040;s.render.resolution_percentage=100
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=91
 s.view_settings.view_transform='AgX'
 if render=='CYCLES':s.cycles.samples=29;s.cycles.use_denoising=False
 w=bpy.data.worlds.new('Clear overcast');s.world=w;w.use_nodes=True
 w.node_tree.nodes.get('Background').inputs[0].default_value=(.57,.66,.72,1);w.node_tree.nodes.get('Background').inputs[1].default_value=world
def camera(s,name,p,look,lens=0):
 d=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler()
 if isinstance(lens,int):d.lens=lens
 else:d.type='ORTHO';d.ortho_scale=lens
 s.camera=o;return o
def light(s,name,p,target,strength,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=strength;d.size=size;d.color=color;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def render(s,path,camera_):s.camera=camera_;s.render.filepath=str(path);bpy.ops.render.render(write_still=True)
def orientation_box(f,key,side,c,lo,hi,m):
 W,D,T=(c[k] for k in ('W','D','T'))
 def w(u,v,z):return {'front':(u,v,z),'back':(u,D-v,z),'left':(v,T+u,z),'right':(W-v,T+u,z)}[side]
 a=w(*lo);b=w(*hi)
 return cuboid(f,key,tuple(min(x,y) for x,y in zip(a,b)),tuple(max(x,y) for x,y in zip(a,b)),m)
def dress_demo(s,c,f):
 # Visual context only. These pieces are intentionally excluded from GLB fixtures.
 W,D,H,T=(c[k] for k in ('W','D','H','T'))
 obs=[]
 for side,ops in c['openings'].items():
  for a,b,z,h,k in ops:
   if z<.001:
    # Door remains open in the main cutaway; geometry only for the exterior staging.
    obs.append(orientation_box(f,'Context painted door and latch',side,c,(a+.028,T*.75,z+.012),(b-.028,T*.75+.047,h-.024),'door-context'))
    obs.append(orientation_box(f,'Context door latch',side,c,(b-.15,T*.60,.95),(b-.082,T*.77,1.0),'metal-context'))
   else:
    obs.extend([orientation_box(f,'Context glazed pane',side,c,(a+.015,T*.54,z+.018),(b-.015,T*.54+.012,h-.018),'glass-context'),
      orientation_box(f,'Context window divider',side,c,((a+b)*.5-.018,T*.51,z+.018),((a+b)*.5+.018,T*.67,h-.018),'edge')])
   for u in (a,b):
    obs.append(orientation_box(f,'Context casing',side,c,(u-.031,-.031,z),(u+.031,.005,h+.041),'trim'))
    obs.append(orientation_box(f,'Context inner casing',side,c,(u-.029,T-.006,z),(u+.029,T+.021,h+.034),'edge'))
   for zz in ([h] if z<.001 else [z,h]):
    obs.append(orientation_box(f,'Context head and sill',side,c,(a-.03,-.032,zz-.028),(b+.03,.005,zz+.028),'trim'))
    obs.append(orientation_box(f,'Context inner frame',side,c,(a-.03,T-.004,zz-.022),(b+.03,T+.022,zz+.022),'edge'))
 # Baseboards make wall/floor junction readable. Break them at every door cut.
 for side,ops in c['openings'].items():
  length=W if side in ('front','back') else D-2*T
  a=T if side in ('front','back') else .0
  end=length-T if side in ('front','back') else length
  for l,r,z,h,k in sorted(ops):
   if z>.001:continue
   if l>a:obs.append(orientation_box(f,'Context baseboard',side,c,(a,T,.003),(l,T+.015,.103),'edge'))
   a=r
  if end>a:obs.append(orientation_box(f,'Context baseboard',side,c,(a,T,.003),(end,T+.015,.103),'edge'))
 # Interior vignette: fitted rug and a single window bench to give scale without obscuring the slabs.
 obs.append(box(f,'Context reading bench top',W-.71,W-.245,1.024,2.77,.433,.49,'floor'))
 for y in (1.08,2.68):
  obs.append(box(f,'Context reading bench leg',W-.65,W-.30,y,y+.065,0,.433,'trim'))
 obs.append(box(f,'Context living room rug',.83,W-.98,1.22,D-1.23,.0007,.007,'yard-context'))
 obs.append(box(f,'Context yard plinth',-1.1,W+1.1,-1.27,D+.92,-c['slab_t']-.13,-c['slab_t']-.005,'yard-context'))
 obs.append(box(f,'Context entry paver',.48,2.34,-1.2,-.061,-.16,-.064,'step-context'))
 # Height gauge is represented by ordinary room details, not text in the scene.
 return obs

def structural_nodes(c,groups):
 W,D,H,T=(c[k] for k in ('W','D','H','T')); out={'slab::southwest-floor-top':(0,0,0),'slab::northeast-floor-top':(W,D,0),
  'ceiling::inside-southwest':(T,T,H),'ceiling::inside-northeast':(W-T,D-T,H),
  'roof::front-left-bearing':(0,0,H),'roof::front-right-bearing':(W,0,H),
  'roof::back-left-bearing':(0,D,H),'roof::back-right-bearing':(W,D,H),
  'roof::front-ridge':(W*.5,0,H+c['rise']),'roof::back-ridge':(W*.5,D,H+c['rise'])}
 for side,ops in c['openings'].items():
  def w(u,z):return {'front':(u,0,z),'back':(u,D,z),'left':(0,T+u,z),'right':(W,T+u,z)}[side]
  for a,b,l,h,i in ops:
   for k,p in [('sill-left',w(a,l)),('sill-right',w(b,l)),('head-left',w(a,h)),('head-right',w(b,h))]:out[f'{i}::{k}']=p
 return out

def part_export(c,groups,f,spec):
 W,D,H,T=(c[k] for k in ('W','D','H','T')); choices=[]
 def add(slug,name,cat,mat,desc,objs,origin=(0,0,0),anc=None):
  choices.append(dict(slug='shell-'+slug,name=name,kind=cat,materialKeys=mat,description=desc,objects=objs,datum=origin,anchors=anc or {}))
 full={'W':3.6576,'D':c['D'],'H':H,'T':T,'openings':{'front':[]},'wallFinish':c['wallFinish']}
 for slug,name,opens in [('wall-blank','Clapboard wall with independent room finish',[]),('wall-door-38x84','Clapboard wall with 38 × 84 in door opening',[(.75,.75+152*TICK,0,336*TICK,'sample-door')]),('wall-window-36x48','Clapboard wall with 36 × 48 in window opening',[(1.2,1.2+144*TICK,144*TICK,336*TICK,'sample-window')])]:
  # Round example openings to the same grid used by the fixtures.
  opens=[(round(a/TICK)*TICK,round(b/TICK)*TICK,z,h,k) for a,b,z,h,k in opens]
  o=make_wall(f,name,'front',full,opens,False);anc={'snap-start':(0,0,0),'snap-end':(full['W'],0,0)}
  for a,b,z,h,k in opens:anc.update({'sill-left':(a,0,z),'sill-right':(b,0,z),'head-left':(a,0,h),'head-right':(b,0,h)})
  add(slug,name,'walls',['siding','interior','edge'],'12 ft reference export; use the recipe to change length or opening layout.',[o],anc=anc)
 add('floor','Six-inch floor slab with independent underside','floors',['floor','ceiling','slab-edge'],'Walkable face at z=0 in Blender. Switch top and underside separately; use one slab between stories.',groups['floor'],anc={'finished-floor-origin':(0,0,0),'opposite-floor-corner':(W,D,0)})
 add('ceiling','Independent flat ceiling panel','ceilings',['ceiling','roof-under','edge'],'A lightweight ceiling when there is no floor above. Locates to the clear room span.',groups['ceiling'],(T,T,H),{'inside-corner-a':(T,T,H),'inside-corner-b':(W-T,D-T,H)})
 # Roof module provides separate export group names; only one hand of symmetrical references is cataloged.
 roof_keys={
  'gable-front':('gable','Gable-end wall infill','walls',['siding','interior','edge'],(0,0,H),'Triangular infill follows the same span, rise and plane as the roof.'),
  'roof-left':('roof-plane','Pitched roof plane / left side','roofs',['roof','roof-under','edge'],(0,0,H),'4:12 left slope, shared ridge datum and eave bearing. Use recipe to resize or produce the mirrored hand.'),
  'roof-right':('roof-plane-right','Pitched roof plane / right side','roofs',['roof','roof-under','edge'],(W,0,H),'4:12 right slope, shared ridge datum and eave bearing.'),
  'ridge':('roof-ridge','Matching roof ridge cap','roofs',['ridge'],(W/2,0,H+c['rise']),'Seats on the same peak as both roof planes.'),
  'fascia-left':('eave-fascia','Matched eave fascia / left side','trim',['trim'],(0,0,H),'Long eave fascia, snapped from the left wall-plate datum.'),
  'soffit-left':('soffit','Matched eave soffit / left side','ceilings',['soffit'],(0,0,H),'Closes the underside under the left eave from the same wall-plate datum.'),
  'rake-front':('rake-trim','Matched gable rake trim','trim',['trim'],(0,0,H),'Pairs both angled edge trims around the front gable.'),
 }
 for key,objs in groups.items():
  if key not in roof_keys:continue
  slug,name,kind,mat,p,desc=roof_keys[key]
  add(slug,name,kind,mat,desc,objs,p,{'reference-datum':p,'front-ridge':(W/2,0,H+c['rise'])} if 'roof' in slug or 'gable' in slug else {'reference-datum':p})
 for item in choices:
  glb(BIN/(item['slug']+'.glb'),item['objects'],item['anchors'],item['datum'])
 return choices

def part_renders(s,choices):
 s.render.engine='CYCLES';s.cycles.samples=12;s.render.resolution_x=s.render.resolution_y=480
 m=bpy.data.materials.new('Preview studio backdrop');m.use_nodes=True;m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.19,.23,.23,1)
 context=[]
 for o in s.objects:
  if o.type=='MESH':context.append((o,o.hide_render));o.hide_render=True
 for item in choices:
  objs=item['objects']
  for o in objs:o.hide_render=False
  pts=[o.matrix_world@Vector(p) for o in objs for p in o.bound_box];mn=Vector(tuple(min(p[i] for p in pts) for i in range(3)));mx=Vector(tuple(max(p[i] for p in pts) for i in range(3)));ct=(mn+mx)*.5
  span=max(mx-mn); target=ct+Vector((1,-1.6,.85))*max(span,1.2)*1.6
  if item['kind']=='ceilings':target.z=ct.z-max(span,1.2)*.85
  cam=camera(s,'Part view',target,ct,float(span*1.6));render(s,OUT/(item['slug']+'.jpg'),cam);bpy.data.objects.remove(cam,do_unlink=True)
  for o in objs:o.hide_render=True
 for o,state in context:o.hide_render=state

def run(spec_file,release=False,geometry_only=False):
 spec=json.loads(spec_file.read_text());slug=spec_file.stem;s=init()
 c,m,f,group=setup(spec,spec.get('label',slug)); nodes=structural_nodes(c,group)
 for name,objs in group.items():
  for o in objs:o['shell_part']=name
 glb(FIX/(slug+'.glb'),flatten(group),nodes)
 if geometry_only:
  if release:part_export(c,group,f,spec)
  return
 if not release:
  bpy.ops.wm.save_as_mainfile(filepath=str(FIX/(slug+'.blend')),compress=True);return
 W,D,H,T=(c[k] for k in ('W','D','H','T'))
 style(s);ct=(W*.5,D*.5,1.14)
 light(s,'Soft warm key',(W+2,-5,H+7),ct,2500,6,(1,.83,.66))
 light(s,'Cool yard bounce',(-4,D+5,H+6),ct,2000,7,(.7,.86,1))
 light(s,'Interior window bounce',(W*.45,D*.45,H-.12),(W*.58,D*.56,.3),122,2.0,(1,.91,.79))
 dress=dress_demo(s,c,f)
 outside=camera(s,'01 Exterior', (W+8,-11,H+7),ct,float(max(W,D)*1.62))
 interior=camera(s,'02 Interior',(.80,D-.48,1.63),(W*.63,.65,1.36),23)
 cutaway=camera(s,'03 Room cutaway',(W+7,-9,H+9),(W*.48,D*.46,.8),float(max(W,D)*1.53))
 s.camera=outside;bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Comanche-House-Shell.blend'),compress=True)
 render(s,BIN/'House-Shell-Assembled.jpg',outside)
 for o in dress:
  if 'glazed pane' in o.name:o.hide_render=True
 render(s,BIN/'House-Shell-Interior.jpg',interior)
 visible={'floor','wall-back','wall-left'}
 for k,objs in group.items():
  if k not in visible:
   for o in objs:o.hide_render=True
 for o in dress:
  if 'Context' in o.name and not any(k in o.name.lower() for k in ('bench','rug','yard')):o.hide_render=True
 render(s,BIN/'House-Shell-Cutaway.jpg',cutaway)
 for o in s.objects:o.hide_render=False
 choices=part_export(c,group,f,spec)
 defs=[{k:v for k,v in it.items() if k not in ('objects',)} for it in choices]
 (OUT/'parts-source.json').write_text(json.dumps(defs,indent=2)+'\n')
 part_renders(s,choices)

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--preset',type=Path,default=ROOT/'presets/sage-cottage.json');parser.add_argument('--release',action='store_true')
 parser.add_argument('--geometry-only',action='store_true')
 arg=parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
 run(arg.preset.resolve(),arg.release,arg.geometry_only)
