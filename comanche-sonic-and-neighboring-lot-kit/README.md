# East Central: Sonic and the Gray House

Seven standalone GLBs for queue items 58–64. The roof and porch of the demolished gray house at 1205 E Central are a dated exterior reconstruction, not a floor plan or survey. The Sonic-side pieces are approximate drive-in modules, not a dated facade replica. The assembly is for comparison and fit, not site coordinates.

| Queue | Model | Evidence and caveat |
| --- | --- | --- |
| 58 | [Sonic drive-in canopy bay](comanche-east-drive-in-canopy-bay.metadata.json) | Repeatable 3.20 m center-run canopy bay. Aerial-supported placement concept; structure, clearance and trim colors are illustrative. |
| 59 | [Drive-in stall menu and intercom pedestal](comanche-east-stall-menu-intercom.metadata.json) | Standalone neutral retro service pedestal with suggested menu graphics and a speaker. Not a copy of a specific store sign. |
| 60 | [Drive-in approach curb island](comanche-east-drive-in-curb-island.metadata.json) | Raised tapered lot island, scaled as a reusable insert. The curb shape, grass and placement are approximations. |
| 61 | [Drive-in canopy-to-building connector](comanche-east-canopy-building-return.metadata.json) | End roof adapter aligned to canopy-roof elevation, with building-line mount datum. A design piece, not a verified building joint. |
| 62 | [1205 E Central — gray house and garage shell](comanche-east-1205-roof-and-shell.metadata.json) | Dimensional study of the demolished gray residence with distinct garage gable, street wing and reconstructed roof massing. The front entry is an opening for the companion porch asset; rooms are deliberately unmodeled. |
| 63 | [1205 E Central — covered porch and entry](comanche-east-1205-porch-entry.metadata.json) | Short stepped concrete porch with slim supports and gray storm door. Position and silhouette derive from dated front views; depth and hardware are approximate. Visual door, not an animated assembly. |
| 64 | [East Central neighboring fence corner and verge](comanche-east-1205-neighbor-fence-corner.metadata.json) | Low chain-link run across a verge corner. Fenced context is evidenced, but corner length, exact installation and slope are estimates. |

## Fit and what was not tested

- Place the covered porch at the shell’s `porch-origin`. Its `house-mount` is at GLB [0, 0, 0]. The porch slab top and the shell threshold share a 0.411 m authoring elevation. The gray storm door is visual and closed.
- Standalone bays repeat at **3.20 m** intervals. The connector is centered at the end bay, with a **2.96 m** deck datum. Kiosks have separate ground pivots.
- All dimensions and markers are editable art values in meters. No runtime collision, playtest or as-built assertion. Detach from old scene placements before using as a replacement.
- The unverified neighboring-lot corner and curb dimensions are original gameplay approximations. The house’s unobserved rear roof and hidden edges remain estimates. No later grooming-shop signs or paint are used on the gray residence.

## Public reference trail

### Sonic / East Central layout
- [2010 USDA NAIP / Texas Geographic Information Office aerial](https://imagery.geographic.texas.gov/server/rest/services/NAIP/NAIP10_NCCIR_1m/ImageServer/exportImage?bbox=-10975578.590610046%2C3749509.400303801%2C-10974509.923498431%2C3750283.0055401456&bboxSR=3857&imageSR=3857&size=1018%2C737&format=jpg&bandIds=0%2C1%2C2&f=image)
- [Official Sonic store 1808 at 1202 E Central](https://www.sonicdrivein.com/locations/us/tx/comanche/1202-e--central/store-1808/)
- [The Comanche Chief, Oct 24 2013 (address history, not architecture)](https://texashistory.unt.edu/ark:/67531/metapth831415/m1/7/)

### 1205 E Central roof and frontage
- [January 2008, straight on](https://www.google.com/maps/@31.8977752,-98.5897929,416a,75y,90t/data=!3m8!1e1!3m6!1sjWOi2lPqut6BwqDxc2jm1Q!2e0!5s20080101T000000!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D0%26panoid%3DjWOi2lPqut6BwqDxc2jm1Q%26yaw%3D0!7i3328!8i1664?entry=ttu&g_ep=EgoyMDI2MTEzMC4wIKXMDSoASAFQAw%3D%3D)
- [January 2008, southwest](https://www.google.com/maps/@31.8977548,-98.5901122,416a,75y,43h,90t/data=!3m8!1e1!3m6!1sVyeeNlUpLJxOY1HhO7nkwg!2e0!5s20080101T000000!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D0%26panoid%3DVyeeNlUpLJxOY1HhO7nkwg%26yaw%3D43!7i3328!8i1664?entry=ttu&g_ep=EgoyMDI2MTEzMC4wIKXMDSoASAFQAw%3D%3D)
- [March 2013, garage side](https://www.google.com/maps/@31.8977241,-98.5901407,417a,75y,43h,90t/data=!3m8!1e1!3m6!1srAwNOA90X40_4M92vI76Fg!2e0!5s20130301T000000!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D0%26panoid%3DrAwNOA90X40_4M92vI76Fg%26yaw%3D43!7i13312!8i6656?entry=ttu&g_ep=EgoyMDI2MTEzMC4wIKXMDSoASAFQAw%3D%3D)
- [March 2013, opposite gable](https://www.google.com/maps/@31.8977637,-98.5894564,417a,75y,311h,90t/data=!3m8!1e1!3m6!1sBU30mpMfDa-yYrntQluy7Q!2e0!5s20130301T000000!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D0%26panoid%3DBU30mpMfDa-yYrntQluy7Q%26yaw%3D311!7i13312!8i6656?entry=ttu&g_ep=EgoyMDI2MTEzMC4wIKXMDSoASAFQAw%3D%3D)
- [2018 Comanche CAD record](https://esearch.comanchecad.org/Property/View/901?year=2018)
- [2010 USDA NAIP / Texas Geographic Information Office aerial](https://imagery.geographic.texas.gov/server/rest/services/NAIP/NAIP10_NCCIR_1m/ImageServer/exportImage?bbox=-10975578.590610046%2C3749509.400303801%2C-10974509.923498431%2C3750283.0055401456&bboxSR=3857&imageSR=3857&size=1018%2C737&format=jpg&bandIds=0%2C1%2C2&f=image)

### Porch detail
- [January 2008, straight on](https://www.google.com/maps/@31.8977752,-98.5897929,416a,75y,90t/data=!3m8!1e1!3m6!1sjWOi2lPqut6BwqDxc2jm1Q!2e0!5s20080101T000000!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D0%26panoid%3DjWOi2lPqut6BwqDxc2jm1Q%26yaw%3D0!7i3328!8i1664?entry=ttu&g_ep=EgoyMDI2MTEzMC4wIKXMDSoASAFQAw%3D%3D)
- [June 2011, clear front](https://www.google.com/maps/@31.8978373,-98.5898198,417a,75y,90t/data=!3m8!1e1!3m6!1sTy_kS0_iW3myO5e4usGdRw!2e0!5s20110601T000000!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D0%26panoid%3DTy_kS0_iW3myO5e4usGdRw%26yaw%3D0!7i13312!8i6656?entry=ttu&g_ep=EgoyMDI2MTEzMC4wIKXMDSoASAFQAw%3D%3D)
- [2018 Comanche CAD record](https://esearch.comanchecad.org/Property/View/901?year=2018)

No source photos, private sketches, or viewer screenshots are embedded in the GLBs or published with this kit. The storefront’s address and the 2010 aerial do not settle individual canopy hardware or 2008 signage.

[Rendered assembly](Sonic-and-the-Gray-House-Assembled.jpg)
