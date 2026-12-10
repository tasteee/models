#!/usr/bin/env python3
"""Independent quarter-inch house shell geometry oracle.

The preset is input only. GLB scene transforms are applied before checks; this
file never invokes Blender or imports the shell generator. No gameplay/physics
claim: rays here verify actual exported surfaces and open apertures.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import argparse
import json
import math
import sys

TICK_M = Q(127,20_000)  # Exactly 6.35 mm per quarter inch.
FLOOR_DEFAULT = 24
WALL_DEFAULT = 24
DOOR_WIDTH = 152
DOOR_HEIGHT = 336
WINDOW_WIDTH = 144
WINDOW_HEIGHT = 192
WINDOW_SILL = 144
EPS_TICK = 2e-3  # ~0.013 mm: float32 GLB tolerance, never a construction gap.


def integer(v, field):
    if isinstance(v,bool) or not isinstance(v,int):
        raise ValueError(f'{field} must be integer ticks, got {v!r}')
    return v


def expect(cond, why):
    if not cond:
        raise AssertionError(why)


@dataclass(frozen=True)
class Aperture:
    kind: str
    wall: str
    along_start: int
    sill: int
    width: int
    height: int

    def check(self, shell):
        side = self.wall.lower()
        if side not in {'front','back','rear','left','right'}:
            raise ValueError(f'invalid wall name {self.wall!r}')
        size = shell.width if side in {'front','back','rear'} else shell.depth
        for k in ('along_start','sill','width','height'):
            integer(getattr(self,k),k)
        expect(self.along_start >= shell.wall and self.along_start + self.width <= size-shell.wall,
               f'{self.kind}: opening spills into a corner joint')
        expect(self.sill >= 0 and self.sill + self.height <= shell.height,
               f'{self.kind}: opening outside vertical wall envelope')
        expected = {'door': (DOOR_WIDTH,DOOR_HEIGHT,0), 'window': (WINDOW_WIDTH,WINDOW_HEIGHT,WINDOW_SILL), 'double-window': (300,WINDOW_HEIGHT,WINDOW_SILL)}
        if self.kind in expected:
            expect((self.width,self.height,self.sill)==expected[self.kind],
                   f'{self.kind}: wrong approved opening profile, got {self.width} × {self.height} at {self.sill} ticks')


@dataclass(frozen=True)
class Shell:
    width: int
    depth: int
    height: int
    floor: int=FLOOR_DEFAULT
    wall: int=WALL_DEFAULT
    pitch: Q=Q(1,2)
    side_overhang: int=0
    gable_overhang: int=0
    openings: tuple[Aperture,...]=()

    def check(self, require_default_floor=False):
        for k in ('width','depth','height','floor','wall','side_overhang','gable_overhang'):
            integer(getattr(self,k),k)
        expect(self.wall==WALL_DEFAULT,'shell must have a 6-inch structural wall')
        expect(self.floor>0 and (self.floor==FLOOR_DEFAULT or not require_default_floor),
               'floor thickness default should be 24 ticks; use explicit separate tests for other thicknesses')
        expect(min(self.width,self.depth)>2*self.wall and self.height>0,'wall envelope is degenerate')
        expect(self.width%2==0,'ridge center must land on an integer tick')
        expect(isinstance(self.pitch,Q) and self.pitch>0,'roof pitch must be rational and positive')
        expect(self.side_overhang>=0 and self.gable_overhang>=0,'negative overhang')
        for a in self.openings:a.check(self)
        for a,b in combinations(self.openings,2):
            if a.wall.replace('back','rear') != b.wall.replace('back','rear'):continue
            U=min(a.along_start+a.width,b.along_start+b.width)-max(a.along_start,b.along_start)
            V=min(a.sill+a.height,b.sill+b.height)-max(a.sill,b.sill)
            expect(U<=0 or V<=0,f'overlapping openings on {a.wall}')
        return self

    def roof_height(self,x):
        """Exact Z-up roof underside height at along-width x, yard edge = x=0/W."""
        return Q(self.height)+self.pitch*min(Q(x),self.width-Q(x))

    @property
    def rise(self):return Q(self.width,2)*self.pitch

    def summary(self):
        self.check()
        return {
            'tick_m':float(TICK_M),'x_span_ticks':[0,self.width],'y_span_ticks':[0,self.depth],
            'floor_z_ticks':[-self.floor,0],'wall_z_ticks':[0,self.height],
            'wall_thickness_ticks':self.wall,'eave_at_wall_top_ticks':self.height,
            'ridge_underside_ticks':float(self.height+self.rise),'rise_ticks':float(self.rise),
            'roof_side_edges_ticks':[-self.side_overhang,self.width+self.side_overhang],
            'roof_end_edges_ticks':[-self.gable_overhang,self.depth+self.gable_overhang],
        }


def pitch_value(raw):
    if isinstance(raw,Q):return raw
    if isinstance(raw,bool):raise ValueError('Boolean pitch')
    if isinstance(raw,str):
        if ':' in raw:r,t=raw.split(':');return Q(r)/Q(t)
        return Q(raw)
    if isinstance(raw,dict):
        for keys in (('rise','run'),('num','den'),('numerator','denominator'),('riseTicks','runTicks'),('rise_ticks','run_ticks')):
            if set(keys)<=raw.keys():return Q(raw[keys[0]],raw[keys[1]])
    if isinstance(raw,(tuple,list)) and len(raw)==2:return Q(raw[0],raw[1])
    if isinstance(raw,(float,int)):return Q(str(raw))
    raise ValueError(f'Unsupported pitch {raw!r}')


def to_authored_tick_points(xyz, handed='default'):
    import numpy as np
    # Blender Z-up authored XYZ -> glTF XYZ = (X,Z,-Y).
    cells=np.asarray(xyz,dtype=np.float64)
    if handed=='default':return np.asarray((cells[...,0],-cells[...,2],cells[...,1])).T/float(TICK_M)
    if handed=='same':return cells/float(TICK_M)
    raise ValueError(f'unknown axis convention {handed!r}')


def load_triangles(path, select=None):
    """Load actual GLB triangles in authored tick coordinates keyed by node name."""
    import numpy as np
    import trimesh
    s=trimesh.load(path,force='scene',process=False)
    out={}
    for name in s.graph.nodes_geometry:
        if select and not select(name):continue
        matrix,key=s.graph.get(name)
        part=s.geometry[key]
        xyz=trimesh.transform_points(part.vertices,matrix)
        coords=to_authored_tick_points(xyz)
        expect(np.isfinite(coords).all(),f'{path}: nonfinite scene coordinates in {name}')
        T=coords[np.asarray(part.faces)]
        cross=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
        expect(np.all(np.linalg.norm(cross,axis=1)>1e-8),f'{path}: degenerate triangle in {name}')
        out[name]=T
    expect(out,f'{path}: no mesh node matched')
    return out


def collect(mesh):
    import numpy as np
    if hasattr(mesh,'values'):return np.concatenate(list(mesh.values()),axis=0)
    return np.asarray(mesh)


def vertical_intersections(T,x,y,axis=2):
    """Independent orthographic ray intersections, exact on rectangular seams too.

    x/y are coordinates of the two non-ray dimensions (in ascending axis
    order); returned intersections are sorted, de-duped ticks along ray axis.
    Zero-area projected triangles are tangent and do not count as intersections.
    """
    import numpy as np
    T=collect(T)
    rem=[q for q in range(3) if q!=axis]
    AX,AY=rem
    A=T[:,0];U=T[:,1]-A;V=T[:,2]-A
    det=U[:,AX]*V[:,AY]-U[:,AY]*V[:,AX]
    mask=np.abs(det)>1e-10
    A,U,V,det=A[mask],U[mask],V[mask],det[mask]
    qx=x-A[:,AX];qy=y-A[:,AY]
    u=(qx*V[:,AY]-qy*V[:,AX])/det
    v=(U[:,AX]*qy-U[:,AY]*qx)/det
    use=(u>=-1e-7)&(v>=-1e-7)&(u+v<=1+1e-7)
    H=np.sort((A[:,axis]+u*U[:,axis]+v*V[:,axis])[use])
    out=[]
    for z in H:
        if not out or z-out[-1]>EPS_TICK:out.append(float(z))
    return out


def assert_values(actual, expected, message):
    a=list(actual);e=list(expected)
    expect(len(a)==len(e) and all(abs(x-y)<=EPS_TICK for x,y in zip(a,e)),
           f'{message}; expected {e!r}, got {a!r} ticks')


def assert_slice(T,x,y,low,high,axis,message):
    # Trim to a constrained axis interval for a wall in the assembled scene.
    h=vertical_intersections(T,x,y,axis)
    assert_values([z for z in h if low[0]-EPS_TICK<=z<=low[1]+EPS_TICK],high,message)


def sampled(start, end, n):
    return [float(start)+(float(end)-float(start))*(i+1)/(n+1) for i in range(n)]


def check_floor_mesh(shell, meshes):
    import numpy as np
    T=collect(meshes)
    pts=T.reshape(-1,3);lo,hi=np.min(pts,axis=0),np.max(pts,axis=0)
    assert_values(lo,[0,0,-shell.floor],'floor min')
    assert_values(hi,[shell.width,shell.depth,0],'floor max')
    checks=0
    for x in sampled(0,shell.width,9):
        for y in sampled(0,shell.depth,9):
            assert_values(vertical_intersections(T,x,y),[-shell.floor,0],f'floor ray ({x},{y})')
            checks+=1
    return checks


def check_aperture_rays(shell,walls):
    T=collect(walls);n=0
    for a in shell.openings:
        side=a.wall.replace('back','rear')
        if side in {'front','rear'}:
            dim=shell.depth;axis=1
        else:dim=shell.width;axis=0
        outer=(0,shell.wall) if side in {'front','left'} else (dim-shell.wall,dim)
        za=a.sill;zb=za+a.height
        for u in sampled(a.along_start,a.along_start+a.width,7):
            for z in sampled(za,zb,7):
                assert_slice(T,u,z,outer,[],axis,f'{a.kind} interior is obstructed on {side}')
                n+=1
        for u in (a.along_start-0.25,a.along_start+a.width+0.25):
            for z in sampled(za,zb,5):
                assert_slice(T,u,z,outer,outer,axis,f'{a.kind} lost a jamb on {side}')
                n+=1
        for z in (za-.25,zb+.25):
            if not 0<z<shell.height:continue
            for u in sampled(a.along_start,a.along_start+a.width,5):
                assert_slice(T,u,z,outer,outer,axis,f'{a.kind} lost header/sill on {side}')
                n+=1
    return n


def check_wall_joints(shell, parts):
    """Each wall owns its corner volumes, not merely coincident wall visuals."""
    import numpy as np
    for key in ('front','rear','left','right'):
        expect(key in parts,f'wall mesh mapping missing {key}')
    def bounds(T):
        p=collect(T).reshape(-1,3);return p.min(axis=0),p.max(axis=0)
    B={key:bounds(T) for key,T in parts.items()}
    for key,(lo,hi) in B.items():
        assert_values([lo[2],hi[2]],[0,shell.height],f'{key} starts/ends at wall height')
        if key in {'front','rear'}:
            want=[0,shell.wall] if key=='front' else [shell.depth-shell.wall,shell.depth]
            assert_values([lo[1],hi[1]],want,f'{key} depth/thickness')
        else:
            want=[0,shell.wall] if key=='left' else [shell.width-shell.wall,shell.width]
            assert_values([lo[0],hi[0]],want,f'{key} depth/thickness')
    for (ka,(la,ha)),(kb,(lb,hb)) in combinations(B.items(),2):
        extent=np.minimum(ha,hb)-np.maximum(la,lb)
        expect(np.any(extent<=EPS_TICK),f'{ka} and {kb} overlap volume ({extent} ticks on each axis)')
    merged=collect({key:collect(T) for key,T in parts.items()})
    checks=0
    for x in (shell.wall/2,shell.width-shell.wall/2):
        for y in (.42,shell.wall-.42,shell.wall+.42,shell.depth-shell.wall-.42,shell.depth-shell.wall+.42,shell.depth-.42):
            # The top through any corner cell or side-wall cell stays contiguous.
            assert_values(vertical_intersections(merged,x,y),[0,shell.height],f'corner mortar must be closed at ({x},{y})')
            checks+=1
    for side,x in (('left',shell.wall/2),('right',shell.width-shell.wall/2)):
        for z in (a+.137 for a in sampled(0,shell.height,7)):
            want=[0,shell.depth]
            for a in shell.openings:
                if a.wall==side and a.sill<z<a.sill+a.height:
                    want.extend([a.along_start,a.along_start+a.width])
            assert_values(vertical_intersections(merged,x,z,axis=1),sorted(want),
                          f'corner join contains an overlapping or stray inner face at ({x},{z})')
            checks+=1
    return checks


def check_roof_mesh(shell,mesh,roofthickness=None):
    import numpy as np
    T=collect(mesh)
    xyz=T.reshape(-1,3)
    assert_values([xyz[:,0].min(),xyz[:,0].max()],[-shell.side_overhang,shell.width+shell.side_overhang],'roof x overhang planes')
    assert_values([xyz[:,1].min(),xyz[:,1].max()],[-shell.gable_overhang,shell.depth+shell.gable_overhang],'roof y overhang planes')
    n=0
    xlist=sorted(set(sampled(-shell.side_overhang,shell.width+shell.side_overhang,13)+[0,shell.width,shell.width/2]))
    for x in xlist:
        for y in sampled(shell.wall,shell.depth-shell.wall,7)+[-.42,shell.depth+.42]:
            sampled_z=vertical_intersections(T,x,y)
            expect(len(sampled_z)>=2,f'roof disappeared or no thickness at ({x},{y})')
            expected=float(shell.roof_height(x))
            assert_values([sampled_z[0]],[expected],f'roof underside slope at ({x},{y})')
            if roofthickness is not None:assert_values([sampled_z[-1]-sampled_z[0]],[roofthickness],
                                                       f'roof vertical thickness at ({x},{y})')
            n+=1
    return n


def check_gables(shell, front, rear):
    import numpy as np
    n=0
    for label, mesh, y_range in [('front',front,(0,shell.wall)),
                                  ('rear',rear,(shell.depth-shell.wall,shell.depth))]:
        T=collect(mesh)
        coords=T.reshape(-1,3)
        badges=[]
        for x,y,z in coords:
            expect(y_range[0]-EPS_TICK<=y<=y_range[-1]+EPS_TICK,f'{label} gable slipped through wall depth')
            expect(z>=shell.height-EPS_TICK and z<=float(shell.roof_height(x))+EPS_TICK,
                   f'{label} gable clips roof underside at ({x},{y},{z})')
            if abs(z-float(shell.roof_height(x)))<=EPS_TICK:badges.append((x,y,z))
        expect(any(abs(x-shell.width/2)<=EPS_TICK for x,y,z in badges),f'{label} gable has no matching high ridge vertex')
        for x in sampled(0,shell.width,19)+[shell.width/2]:
            hi=float(shell.roof_height(x))
            span=hi-shell.height
            d=min(.25,span*.1)
            # Gables intentionally omit interface caps at foundation/roof junctions.
            # Shoot horizontally through just beneath/above the exact analytic slope.
            for z in (shell.height+d,hi-d):
                assert_values(vertical_intersections(T,x,z,axis=1),y_range,f'{label} gable opening under roof at x={x}')
                n+=1
            for z in (shell.height-d,hi+d):
                assert_values(vertical_intersections(T,x,z,axis=1),[],f'{label} gable overrun at x={x}')
                n+=1
    return n


def unpack_preset(preset):
    w=integer(preset['widthTicks'],'widthTicks')
    d=integer(preset['depthTicks'],'depthTicks')
    h=integer(preset['wallHeightTicks'],'wallHeightTicks')
    t=integer(preset['wallThicknessTicks'],'wallThicknessTicks')
    f=integer(preset.get('floorThicknessTicks',FLOOR_DEFAULT),'floorThicknessTicks')
    overhang=integer(preset['overhangTicks'],'overhangTicks')
    rise=integer(preset['riseTicks'],'riseTicks')
    roof=integer(preset['roofThicknessTicks'],'roofThicknessTicks')
    ceiling=integer(preset['ceilingThicknessTicks'],'ceilingThicknessTicks')
    expect(overhang>0,'the gable roof needs positive overhang')
    expect(roof>0 and ceiling==6,'positive roof thickness and a 6-tick nonstructural ceiling required')
    ope=[]
    raw=preset['openings']
    expect(isinstance(raw,list),'openings must be an array')
    ids=set()
    for a in raw:
        side=a['side']
        aim=integer(a['offsetTicks'],'offsetTicks')+(t if side in {'left','right'} else 0)
        w0=a['widthTicks']; h0=a['heightTicks']; sill=a['sillTicks']
        ident=a['id']
        expect(ident not in ids,f'duplicate opening ID {ident!r}')
        ids.add(ident)
        hint=str(ident).lower()
        if 'double' in hint and 'window' in hint:kind='double-window'
        elif 'door' in hint or (sill==0 and h0==DOOR_HEIGHT):kind='door'
        elif 'window' in hint or (sill==WINDOW_SILL and h0==WINDOW_HEIGHT):kind='window'
        else:
            expect(False,f'unsupported opening {ident!r}; need explicit approved door/window geometry')
        ope.append(Aperture(kind,side,aim,sill,w0,h0))
    S=Shell(w,d,h,f,t,Q(rise,w)*2,overhang,overhang,tuple(ope))
    expect(Q(1,4)<=S.pitch<=Q(1),'roof pitch must be 3:12 through 12:12')
    expect(ceiling<=t*S.pitch,'ceiling clips the roof underside at its shallowest edge')
    expect(h>S.side_overhang*S.pitch,'overhang underside intersects finished grade')
    S.check(require_default_floor=('floorThicknessTicks' not in preset or preset.get('floorThicknessTicks')==24))
    expect(S.rise==rise,'the intended rise must be derived from half-span and pitch')
    if 'pitch' in preset:expect(S.pitch==pitch_value(preset['pitch']),'preset pitch does not match width and rise')
    return S,roof,ceiling


def check_ceiling_mesh(S,meshes,thickness):
    import numpy as np
    T=collect(meshes)
    xyz=T.reshape(-1,3)
    assert_values(xyz.min(axis=0),[S.wall,S.wall,S.height],'ceiling min bounds')
    assert_values(xyz.max(axis=0),[S.width-S.wall,S.depth-S.wall,S.height+thickness],'ceiling max bounds')
    n=0
    for x in sampled(S.wall,S.width-S.wall,5):
        for y in sampled(S.wall,S.depth-S.wall,5):
            vals=vertical_intersections(T,x,y)
            assert_values(vals,[S.height,S.height+thickness],f'ceiling slab inside-only at {x},{y}')
            n+=1
    return n


def named_parts(mesh,S,preset,explicit=None):
    """Use GLB node IDs first. A bounds fallback handles unlabelled single-part nodes."""
    import re
    import numpy as np
    parts={}
    def put(role,n,T):parts.setdefault(role,{})[n]=T
    for name,T in mesh.items():
        if explicit:
            r=explicit.get(name)
            if r:
                put(r,name,T)
                continue
        n=re.sub(r'(?<=[a-z])(?=[A-Z])',' ',name).lower()
        n=re.sub(r'[^a-z0-9]+',' ',n)
        w=set(n.split())
        s='rear' if {'back','rear'}&w else 'front' if 'front' in w else 'left' if 'left' in w else 'right' if 'right' in w else None
        if ('gable' in w or 'gables' in w) and s in {'front','rear'}:
            put('gable_'+s,name,T)
            continue
        if 'ridge' in w or 'fascia' in w or 'rake' in w:
            put('roof_trim',name,T);continue
        if 'soffit' in w or 'roof' in w:
            put('roof',name,T);continue
        if 'ceiling' in w:
            put('ceiling',name,T);continue
        if 'floor' in w:
            put('floor',name,T);continue
        if ('wall' in w or 'walls' in w) and s is not None:
            put(s,name,T);continue
        xyz=T.reshape(-1,3);lo=xyz.min(axis=0);hi=xyz.max(axis=0)
        candidate={
            'floor':([0,0,-S.floor],[S.width,S.depth,0]),
            'ceiling':([S.wall,S.wall,S.height],[S.width-S.wall,S.depth-S.wall,S.height+preset['ceilingThicknessTicks']]),
            'front':([0,0,0],[S.width,S.wall,S.height]),
            'rear':([0,S.depth-S.wall,0],[S.width,S.depth,S.height]),
            'left':([0,S.wall,0],[S.wall,S.depth-S.wall,S.height]),
            'right':([S.width-S.wall,S.wall,0],[S.width,S.depth-S.wall,S.height]),
            'gable_front':([0,0,S.height],[S.width,S.wall,float(S.height+S.rise)]),
            'gable_rear':([0,S.depth-S.wall,S.height],[S.width,S.depth,float(S.height+S.rise)]),
        }
        match=next((k for k,(a,b) in candidate.items()
                    if np.all(np.abs(lo-a)<=EPS_TICK) and np.all(np.abs(hi-b)<=EPS_TICK)),None)
        if match:put(match,name,T)
        else:
            rooflo=[-S.side_overhang,-S.gable_overhang,float(S.roof_height(-S.side_overhang))]
            roofhi=[S.width+S.side_overhang,S.depth+S.gable_overhang,float(S.height+S.rise)+preset['roofThicknessTicks']]
            if np.all(np.abs(lo-rooflo)<=EPS_TICK) and np.all(np.abs(hi-roofhi)<=EPS_TICK):
                put('roof',name,T)
            else: put('unused',name,T)
    return parts


def check_anchor_nodes(glb, S, preset):
    import struct
    import numpy as np
    data=glb.read_bytes()
    expect(data[:8]==b'glTF\x02\0\0\0',f'{glb.name}: invalid GLB 2.0 data')
    length,chunk=struct.unpack_from('<II',data,12)
    expect(chunk==0x4e4f534a,f'{glb.name}: missing JSON GLB chunk')
    gltf=json.loads(data[20:20+length])
    nodes=gltf['nodes']
    by_name={}
    parent={}
    for i,n in enumerate(nodes):
        by_name[n.get('name','')]=i
        for j in n.get('children',[]):parent[j]=i
    def tx(index):
        n=nodes[index]
        if 'matrix' in n:M=np.asarray(n['matrix'],float).reshape((4,4),order='F')
        else:
            x,y,z,w=n.get('rotation',[0,0,0,1])
            A=np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],
                        [2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],
                        [2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
            M=np.eye(4)
            M[:3,:3]=A@np.diag(n.get('scale',[1,1,1]))
            M[:3,3]=n.get('translation',[0,0,0])
        return tx(parent[index])@M if index in parent else M
    W,D,H,T=(S.width,S.depth,S.height,S.wall)
    wanted={'slab::southwest-floor-top':(0,0,0),'slab::northeast-floor-top':(W,D,0),
            'ceiling::inside-southwest':(T,T,H),'ceiling::inside-northeast':(W-T,D-T,H),
            'roof::front-left-bearing':(0,0,H),'roof::front-right-bearing':(W,0,H),
            'roof::back-left-bearing':(0,D,H),'roof::back-right-bearing':(W,D,H),
            'roof::front-ridge':(W/2,0,H+S.rise),'roof::back-ridge':(W/2,D,H+S.rise)}
    for ap,source in zip(S.openings,preset['openings']):
        q,r,b,a=ap.along_start,ap.along_start+ap.width,ap.sill,ap.sill+ap.height
        for k,(u,z) in {'sill-left':(q,b),'sill-right':(r,b),'head-left':(q,a),'head-right':(r,a)}.items():
            pts={'front':(u,0,z),'back':(u,D,z),'left':(0,u,z),'right':(W,u,z)}
            wanted[f"{source['id']}::{k}"]=pts[ap.wall]
    for name,pos in wanted.items():
        expect(name in by_name,f'{glb.name}: missing attachment node {name}')
        i=by_name[name]
        expect('mesh' not in nodes[i],f'{name}: snap target must be a bare transform node')
        assert_values(to_authored_tick_points([tx(i)[:3,3]])[0],pos,f'{glb.name}: snap node {name}')
    return len(wanted)



def check_finish_faces(glb,preset,S):
    import struct
    import numpy as np
    data=glb.read_bytes()
    length=struct.unpack_from('<I',data,12)[0]
    gltf=json.loads(data[20:20+length])
    offset=20+length+8
    def positions(i):
        a=gltf['accessors'][i]
        b=gltf['bufferViews'][a['bufferView']]
        expect(a['componentType']==5126,'material channel uses non-float coordinates')
        dim={'VEC3':3,'VEC2':2}[a['type']]
        stride=b.get('byteStride',dim*4)
        return np.ndarray((a['count'],dim),dtype='<f4',buffer=data,
                          offset=offset+b.get('byteOffset',0)+a.get('byteOffset',0),strides=(stride,4))
    mats=gltf['materials']
    opts={'floor': [('finish-'+preset.get('floorFinish','floor'),0,[S.width,S.depth]),
                    ('finish-ceiling',-S.floor,[S.width,S.depth])],
          'ceiling': [('finish-ceiling',S.height,[S.width-2*S.wall,S.depth-2*S.wall]),
                      ('finish-roof-under',S.height+preset['ceilingThicknessTicks'],
                       [S.width-2*S.wall,S.depth-2*S.wall])]}
    checked=0
    for role,pack in opts.items():
        nodes=[n for n in gltf['nodes'] if n.get('extras',{}).get('shell_part')==role]
        expect(len(nodes)==1,f'{role} must be a single authored mesh node, not stacked duplicates')
        node=nodes[0]
        # Per-face UV semantics are in mesh-local authored coords; this fixture
        # publishes each slab directly without an independent coordinate transform.
        expect(not any(k in node for k in ('matrix','rotation','translation','scale')),
               f'{role}: unsupported independent local transform')
        parts=gltf['meshes'][node['mesh']]['primitives']
        table={mats[tri['material']]['name']:tri for tri in parts}
        for label,z,coverage in pack:
            expect(label in table,f'{role}: missing independent finish slot {label}')
            attr=table[label]['attributes']
            xyz=positions(attr['POSITION'])
            want=positions(attr['TEXCOORD_0'])
            assert_values([min(xyz[:,1])/float(TICK_M),max(xyz[:,1])/float(TICK_M)],[z,z],f'{role}: finish {label} attached to correct face')
            assert_values((want.max(axis=0)-want.min(axis=0))/float(TICK_M),coverage,
                          f'{role} {label} one UV unit per meter, independent of slab size')
            checked+=1
    return checked


def check_duplicate_triangles(meshes):
    import numpy as np
    refs={}
    for node,tri in meshes.items():
        pts=np.rint(tri / EPS_TICK).astype(np.int64)
        for t in pts:
            k0=tuple(sorted(tuple(v) for v in t))
            expect(k0 not in refs,f'double-drawn coincident triangle: {node} and {refs.get(k0)}')
            refs[k0]=node
    return len(refs)


def check_fixture(preset,glb,explicit=None):
    S,roof,ceiling=unpack_preset(preset)
    raw=load_triangles(glb)
    part=named_parts(raw,S,preset,explicit)
    needed={'floor','ceiling','front','rear','left','right','gable_front','gable_rear','roof'}
    expect(needed<=part.keys(),f'{glb.name}: unmapped roles {sorted(needed-part.keys())}; GLB nodes: {list(raw)}')
    walls={k:part[k] for k in ('front','rear','left','right')}
    stats={
        'floor_samples':check_floor_mesh(S,part['floor']),
        'ceiling_samples':check_ceiling_mesh(S,part['ceiling'],ceiling),
        'corner_samples':check_wall_joints(S,walls),
        'opening_samples':check_aperture_rays(S,{k:collect(v) for k,v in walls.items()}),
        'roof_samples':check_roof_mesh(S,part['roof'],roof),
        'gable_samples':check_gables(S,part['gable_front'],part['gable_rear']),
        'attachment_nodes':check_anchor_nodes(glb,S,preset),
        'nonduplicate_triangles':check_duplicate_triangles(raw),
        'finish_orientation_and_uv_checks':check_finish_faces(glb,preset,S),
    }
    return {
        **S.summary(),**stats,'mesh_nodes':len(raw),'unclassified_nodes':list(part.get('unused',{}).keys()),
        'aperture_profile_ids':[a.kind for a in S.openings],
    }


def main():
    base=Path(__file__).resolve().parent
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('presets',nargs='*',type=Path,help='Preset files; default presets/*.json beside this script')
    p.add_argument('--fixtures',type=Path,default=base/'room-fixtures')
    p.add_argument('--roles',type=Path,help='Optional map from GLB node name to QA role if bounds and keywords are ambiguous')
    p.add_argument('--preset-only',action='store_true',help='Verify input and exact-grid contract without GLBs')
    p.add_argument('--output',type=Path,default=base/'independent-shell-qa.json')
    ns=p.parse_args()
    paths=ns.presets or sorted((base/'presets').glob('*.json'))
    expect(paths,'No presets supplied')
    role=json.loads(ns.roles.read_text()) if ns.roles else None
    result={}
    for f in paths:
        P=json.loads(f.read_text())
        S,roof,ceiling=unpack_preset(P)
        result[f.stem]=S.summary() if ns.preset_only else check_fixture(P,ns.fixtures/(f.stem+'.glb'), role)
        print(f'{f.stem}: passed {sum(n for k,n in result[f.stem].items() if k.endswith("_samples"))} geometry rays; '
              f'{S.width} × {S.depth} ticks, roof rise {S.rise} ticks',flush=True)
    data={'mode':'preset' if ns.preset_only else 'glb-independent','presets':result}
    ns.output.write_text(json.dumps(data,indent=2)+'\n')
    print(f'Wrote {ns.output}')

if __name__=='__main__':
    main()
