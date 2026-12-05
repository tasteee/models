/* npm install --no-save @dimforge/rapier3d-compat@0.17.3
   node verify-walks.mjs
   Reads the published collision GLBs, not separately guessed collision boxes. */
import fs from 'node:fs';
import assert from 'node:assert/strict';
import RAPIER from '@dimforge/rapier3d-compat/rapier.es.js';
await RAPIER.init();
const fx=JSON.parse(fs.readFileSync(new URL('./layout-fixtures.json',import.meta.url),'utf8'));
const I=.0254,vec=(x,y,z)=>({x,y,z}), abs=Math.abs;
const src=new URL('./',import.meta.url);
function repoFile(name){
 const local=new URL('github-binary/'+name,src);
 return fs.existsSync(local)?local:new URL(name,src);
}
function meshFor(slug){
 const bytes=fs.readFileSync(repoFile('street-'+slug+'-collision.glb'));
 assert.equal(bytes.toString('ascii',0,4),'glTF');
 const len=bytes.readUInt32LE(12), j=JSON.parse(bytes.toString('utf8',20,20+len)),base=28+len;
 assert.equal(j.meshes.length,1);
 const node=j.nodes.find(n=>n.mesh===0);
 assert.ok(node&&!node.matrix&&!node.scale&&!node.rotation&&!node.translation);
 const prim=j.meshes[0].primitives[0];
 function rd(i,dim){
  const a=j.accessors[i],v=j.bufferViews[a.bufferView],start=base+(v.byteOffset??0)+(a.byteOffset??0);
  const reader={5126:'readFloatLE',5125:'readUInt32LE',5123:'readUInt16LE',5121:'readUInt8'}[a.componentType];
  const size={5126:4,5125:4,5123:2,5121:1}[a.componentType];assert.ok(reader&&size);
  return Array.from({length:a.count*dim},(_,n)=>bytes[reader](start+Math.floor(n/dim)*(v.byteStride??size*dim)+(n%dim)*size));
 }
 return [rd(prim.attributes.POSITION,3),rd(prim.indices,1)];
}
function addPiece(world,[slug,dx,dy,dz,yaw]){
 const [p,i]=meshFor(slug),a=yaw*Math.PI/180,c=Math.cos(a),s=Math.sin(a);
 const w=p.map((_,j)=>{
  const k=j-j%3, x=p[k], y=-p[k+2], z=p[k+1];
  return [x*c-y*s+dx*I,z+dz*I,-(x*s+y*c+dy*I)][j%3]
 });
 world.createCollider(RAPIER.ColliderDesc.trimesh(Float32Array.from(w),Uint32Array.from(i)));
}
function populate(world,fixture){
 for(const p of fixture.pieces)addPiece(world,p);
 for(const [xa,ya,za,xb,yb,zb] of fixture.context_boxes){
  world.createCollider(RAPIER.ColliderDesc.cuboid((xb-xa)*I/2,(zb-za)*I/2,(yb-ya)*I/2)
   .setTranslation((xa+xb)*I/2,(za+zb)*I/2,-(ya+yb)*I/2));
 }
 world.step();
}
function ground(w,x,y,exclude){
 const ray=new RAPIER.Ray(vec(x,2,-y),vec(0,-1,0));
 const hit=w.castRay(ray,2.4,true,undefined,undefined,exclude);
 return hit?2-hit.timeOfImpact:null;
}
const results=[];
for(const [demo,fixture] of Object.entries(fx).filter(([,f])=>f.routes)){
 for(const route of fixture.routes){
  const world=new RAPIER.World(vec(0,-9.81,0));
  populate(world,fixture);
  const kcc=world.createCharacterController(.004);kcc.setMaxSlopeClimbAngle(Math.PI/4);kcc.setMinSlopeSlideAngle(Math.PI/4);
  kcc.enableSnapToGround(.185);if(route.allow_steps)kcc.enableAutostep(.206,.10,false);
  const [x,y,z]=route.waypoints[0];
  const first=ground(world,x*I,y*I);assert.notEqual(first,null);
  assert.ok(abs(first-z*I)<.035,JSON.stringify({route:route.name,first,z}));
  const height=.81, rb=world.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased().setTranslation(x*I,first+height+.006,-y*I));
  const coll=world.createCollider(RAPIER.ColliderDesc.capsule(.585,.225),rb);
  const step=.039,tol=.048;
  let old=[x,y,z],min=99,max=-99,n=0,miss=0;
  for(const aim of route.waypoints.slice(1)){
    const [ax,ay,az]=aim,r=Math.hypot((ax-old[0])*I,(ay-old[1])*I),N=Math.ceil(r/step),wpt=vec(ax*I,az*I,-ay*I);
    for(let i=1;i<=N+15;i++){
      const pos=rb.translation();
      const ex=wpt.x-pos.x,ez=wpt.z-pos.z,len=Math.hypot(ex,ez);
      const v=len>step?step/len:1;
      kcc.computeColliderMovement(coll,vec(ex*v,-.018,ez*v));
      const a=kcc.computedMovement(),np=vec(pos.x+a.x,pos.y+a.y,pos.z+a.z);
      rb.setNextKinematicTranslation(np);world.step();n++;
      const g=ground(world,np.x,-np.z,coll);assert.notEqual(g,null,JSON.stringify({demo,route:route.name,np}));
      const ft=np.y-height;min=Math.min(min,ft);max=Math.max(max,ft);
      if(ft-g>.23)miss++;
      assert.ok(ft-g>-.025&&ft-g<.255,JSON.stringify({issue:'fall/blocked',demo,route:route.name,np,g}));
      if(len<.002&&i>=N&&abs(ft-g)<.016)break;
    }
    const pos=rb.translation(),error=Math.hypot(wpt.x-pos.x,wpt.z-pos.z);
    assert.ok(error<tol&&abs(pos.y-height-wpt.y)<.033,JSON.stringify({issue:'failed to reach milestone',demo,route:route.name,wpt,pos,error}));
    old=aim;
  }
  assert.ok(miss<3,JSON.stringify({demo,route:route.name,miss}));
  results.push({demo,route:route.name,simulationTicks:n,lowestFootM:+min.toFixed(4),highestFootM:+max.toFixed(4),result:'pass'});
  world.free();
 }
}
console.log(JSON.stringify(results,null,2));
