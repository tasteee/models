// Standalone clearance proof for the included illustrative layout.
// npm install --no-save @dimforge/rapier3d-compat@0.17.3
import fs from 'node:fs'
import assert from 'node:assert/strict'
import RAPIER from '@dimforge/rapier3d-compat/rapier.es.js'
const cfg=JSON.parse(fs.readFileSync(new URL('./layout-fixture.json',import.meta.url)))
const meta=(slug)=>{
 const dir=slug.startsWith('retail-')?'../store-interior-kit/':slug.startsWith('cstore-')?'../convenience-store-addon/':slug.startsWith('dining-')||slug.startsWith('restaurant-')?'../restaurant-read-kit/':'./'
 return JSON.parse(fs.readFileSync(new URL(dir+slug+'.metadata.json',import.meta.url)))
}
const inch=.0254, vec=(x,y,z)=>({x,y,z})
await RAPIER.init()
const world=new RAPIER.World(vec(0,0,0))
for(const [x0,y0,z0,x1,y1,z1] of cfg.wall_boxes_inches){
 const half=[(x1-x0)*inch/2,(y1-y0)*inch/2,(z1-z0)*inch/2]
 world.createCollider(RAPIER.ColliderDesc.cuboid(...half).setTranslation((x1+x0)*inch/2,(y1+y0)*inch/2,(z1+z0)*inch/2))
}
for(const [slug,x,y,z,rotation] of cfg.placements_inches){
 const c=meta(slug).collision
 if(!c.is_solid)continue
 const a=rotation*Math.PI/180
 const [lx,dy,lz]=c.offset
 const pos=[x*inch+lx*Math.cos(a)+lz*Math.sin(a),y*inch+dy,z*inch-lx*Math.sin(a)+lz*Math.cos(a)]
 world.createCollider(RAPIER.ColliderDesc.cuboid(...c.dimensions.map(x=>x/2)).setTranslation(...pos).setRotation({x:0,y:Math.sin(a/2),z:0,w:Math.cos(a/2)}))
}
const [x,z]=cfg.route_inches[0]
const body=world.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased().setTranslation(x*inch,.816,z*inch))
const collider=world.createCollider(RAPIER.ColliderDesc.capsule(.585,.225),body)
const walker=world.createCharacterController(.006)
world.step()
let steps=0
for(const [x1,z1] of cfg.route_inches.slice(1)){
 for(let k=0;k<300;k++){
  const p=body.translation(), dx=x1*inch-p.x,dz=z1*inch-p.z,d=Math.hypot(dx,dz)
  if(d<.002)break
  const f=Math.min(1,.035/d)
  walker.computeColliderMovement(collider,vec(dx*f,0,dz*f))
  const out=walker.computedMovement()
  assert.ok(Math.hypot(out.x-dx*f,out.z-dz*f)<.00025,'obstructed near '+JSON.stringify(p))
  body.setNextKinematicTranslation(vec(p.x+out.x,p.y,p.z+out.z));world.step();steps++
 }
 assert.ok(Math.hypot(body.translation().x-x1*inch,body.translation().z-z1*inch)<.005)
}
const c=meta('sandwich-ingredient-counter-60')
assert.equal(c.attachment_points.filter(x=>x.id.startsWith('pan-')).length,12)
console.log('PASS: 45 cm capsule walked from entrance to order, pickup, staff prep aisle, and exit in '+steps+' steps.')
