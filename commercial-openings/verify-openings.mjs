/* npm install --no-save @dimforge/rapier3d-compat@0.17.3
   node verify-openings.mjs
   This is a stand-alone import/collision fixture; it does not patch the game. */
import fs from 'node:fs';
import assert from 'node:assert/strict';
import RAPIER from '@dimforge/rapier3d-compat/rapier.es.js';
await RAPIER.init();
const file=f=>new URL(f,import.meta.url),data=JSON.parse(fs.readFileSync(file('fit-data.json'),'utf8'));
const v=(x,y,z)=>({x,y,z});
function glb(k){
    const path=file('github-binary/'+k+'.glb'),b=fs.readFileSync(fs.existsSync(path)?path:file(k+'.glb'));
    assert.equal(b.toString('ascii',0,4),'glTF');
    return JSON.parse(b.toString('utf8',20,20+b.readUInt32LE(12)));
}
function cube(world,low,high,position=[0,0,0],yaw=0,mirror=false){
    const c=low.map((n,i)=>(n+high[i])*.5),r=low.map((n,i)=>(high[i]-n)*.5);
    const sign=mirror?-1:1,xx=Math.cos(yaw)*c[0]*sign+Math.sin(yaw)*c[2],zz=-Math.sin(yaw)*c[0]*sign+Math.cos(yaw)*c[2];
    world.createCollider(RAPIER.ColliderDesc.cuboid(...r).setTranslation(xx+position[0],c[1]+position[1],zz+position[2]).setRotation({x:0,y:Math.sin(yaw/2),z:0,w:Math.cos(yaw/2)}));
}
function verifyBounds(k,d){
    const frame=glb(d.frame_id),leaf=glb(d.leaf_id);
    const lhs=frame.nodes.find(i=>i.name===(k==='single'?'leaf-hinge':'leaf-hinge-left')),rhs=frame.nodes.find(i=>i.name===(k==='single'?'leaf-hinge-right-mirrored':'leaf-hinge-right'));
    assert.ok(lhs&&rhs);
    for(let i=0;i<3;i++){
        assert.ok(Math.abs(lhs.translation[i]-d.hinge_left_m[i])<1e-6);
        assert.ok(Math.abs(rhs.translation[i]-d.hinge_right_m[i])<1e-6);
    }
    assert.ok(leaf.nodes.some(n=>n.name==='leaf-glass')&&leaf.nodes.some(n=>n.name==='exterior-hardware-mount'));
    // Sample the body sweep against adjacent wall and jamb. Decorative hardware
    // isn't part of the leaf collision proxy.
    const [lo,hi]=d.closed_leaf_box_m;
    for (let deg=0;deg<=90;deg++){
        const th=deg*Math.PI/180,c=Math.cos(th),s=Math.sin(th);
        for(let i=0;i<58;i++)for(let j=0;j<9;j++){
            const xx=lo[0]+(hi[0]-lo[0])*i/57,zz=lo[2]+(hi[2]-lo[2])*j/8,
            gx=d.hinge_left_m[0]+xx*c+zz*s,gz=d.hinge_left_m[2]-xx*s+zz*c;
            assert.ok(!(gx<-d.rough_opening_m[0]/2-.00005&&gz>-.07619&&gz<.07619),k+' leaf overlaps wall at '+deg);
            for (const [a,b] of d.fixed_frame_boxes_m.slice(0,4)){
                assert.ok(!(gx>a[0]+.00004&&gx<b[0]-.00004&&gz>a[2]+.00004&&gz<b[2]-.00004),k+' body overlaps frame at '+deg);
            }
        }
    }
}
function scene(k,mode,x){
    const d=data[k],w=new RAPIER.World(v(0,-9.81,0));
    cube(w,[-4,-.2,-4],[4,0,4]);
    const W=d.rough_opening_m[0]/2,H=d.rough_opening_m[1];
    cube(w,[-4,0,-.0762],[-W,3,.0762]);cube(w,[W,0,-.0762],[4,3,.0762]);cube(w,[-W,H,-.0762],[W,3,.0762]);
    d.fixed_frame_boxes_m.forEach(([a,b])=>cube(w,a,b));
    cube(w,...d.closed_leaf_box_m,d.hinge_left_m,mode==='closed'?0:Math.PI/2);
    if(k==='pair')cube(w,...d.closed_leaf_box_m,d.hinge_right_m,mode==='both'?-Math.PI/2:0,true);
    w.step();
    const b=w.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased().setTranslation(x,.820,1.45));
    const coll=w.createCollider(RAPIER.ColliderDesc.capsule(.585,.225),b),cc=w.createCharacterController(.004);
    cc.enableAutostep(.175,.09,false);cc.enableSnapToGround(.16);cc.setMaxSlopeClimbAngle(Math.PI/4);
    for(let i=0;i<95;i++){
        const z=b.translation(),m=Math.max(-.044,-1.45-z.z);
        cc.computeColliderMovement(coll,v(0,-.017,m));
        const d=cc.computedMovement();b.setNextKinematicTranslation(v(z.x+d.x,z.y+d.y,z.z+d.z));w.step();
    }
    const res=b.translation(),open=mode!=='closed';
    assert.equal(res.z<-.75,open,JSON.stringify({k,mode,res}));
    assert.ok(Math.abs(res.y-.814)<.055,JSON.stringify({k,mode,res}));
    console.log(k,mode,open?'avatar passed':'avatar blocked','z='+res.z.toFixed(3)+'m');
    w.free();
}
verifyBounds('single',data.single);verifyBounds('pair',data.pair);
scene('single','closed',0);scene('single','left',0);
scene('pair','closed',-.45);scene('pair','left',-.52);scene('pair','both',0);
for(const [id,key] of [['storefront-window-36x48','native'],['storefront-window-96x60','low'],['storefront-window-96x72','tall']]){
    const d=data[key],g=glb(id);assert.ok(d.glass_nodes.every(n=>g.nodes.some(p=>p.name===n)));
    const w=new RAPIER.World(v(0,-9.81,0));
    const y=d.sill_m+.45,r=new RAPIER.Ray(v(key==='native'?0:-.66,y,1),v(0,0,-1));w.step();
    assert.equal(w.castRay(r,2,true),null);
    for(const [a,b] of d.pane_proxy_m)cube(w,[a[0],a[1]+d.sill_m,a[2]],[b[0],b[1]+d.sill_m,b[2]]);
    w.step();assert.ok(w.castRay(r,2,true),id+' glass failed to block test ray');
    console.log(id,'fixed glazing proxy blocked a ray; removing it leaves the pane open');
    w.free();
}
