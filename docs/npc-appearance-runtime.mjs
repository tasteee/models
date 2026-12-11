// Pure mapping. Take returned linear RGB values to each actor's own material instances.
// Never mutate shared GLB-cached materials. Let the engine implement copying and writes.
const clamp=x=>Math.max(0,Math.min(1,x));
const sRGBToLinear=x=>x<=0.04045 ? x/12.92 : ((x+0.055)/1.055)**2.4;
export function hexToLinearRGB(color) {
  if(typeof color!=="string" || !/^#[0-9a-f]{6}$/i.test(color))throw new Error("Expected a six-digit sRGB hex color.");
  return [1,3,5].map(i=>sRGBToLinear(parseInt(color.slice(i,i+2),16)/255));
}
export function appearanceEdits(metadata,state) {
  if(state?.version!==1)throw new Error("Unsupported NPC appearance version.");
  if(state.assetId && state.assetId!==metadata.id)throw new Error("NPC appearance asset mismatch.");
  const p=metadata.extensions?.appearanceProfile;
  if(p?.version!==1)throw new Error("Asset has no supported appearance profile.");
  const edits=new Map();
  const use=(definitions,colors)=>{
    for(const [id,value] of Object.entries(colors??{})){
      const slots=definitions[id];
      if(!slots)throw new Error("Unavailable appearance slot: "+id);
      const rgb=hexToLinearRGB(value);
      for(const slot of slots)edits.set(slot.material,rgb.map((c,i)=>clamp(c*slot.multiplyLinear[i])));
    }
  };
  use(p.channels??{},state.colors);
  use(p.outfitColors??{},state.outfitColors);
  return [...edits.entries()].map(([material,linearRGB])=>({material,linearRGB}));
}
