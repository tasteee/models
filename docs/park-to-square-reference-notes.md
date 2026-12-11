# Reference notes and fit limits

The filenames in each kit README identify the photos inspected. The visual studies borrow forms from the cited scenes, not pixels or building plans. Models are in metres. Measured values describe the delivered geometry, not the real structures. Station coordinates are approximations and imagery camera coordinates are not roof centres.

| Area | What we can stand behind | What we did not assume |
| --- | --- | --- |
| Park loop | January 2008 views show the far pavilion and south-loop shelter; the independent 2026 source shows Pavilion No. 2's present form. | The modern No. 2 is not automatically the far pavilion. Unseen structural details are approximated. |
| Restrooms | The modern tan-metal photo supports a shape study. The map identifies two separate park restroom positions. | Neither map point is matched to the pictured exterior. We did not attach the tan building to a specific mapped footprint or give it a childhood-era date. |
| Pool | January 2008 approach photos support the low gabled silhouette and materials. | The reusable basin and deck are not a surveyed layout or a claim about the pool before or after renovation. |
| Ballfields | Modern oblique views show the central group, dugouts, lighting and backstop silhouettes; older views give limited context. | The exact orientation and extent of each field and fence are approximate. |
| Creek and overpass | Modern park photos show the low-water dip; Indian Creek Drive has a separate concrete bridge. West Central crosses the railway on the Dingwall Overpass. | The kit is not engineering or road safety guidance; clearances and grade are for the models only. |
| West Central | The W Central sampling runs from the highway split/Bayer and Stripes to the Brookshire’s approach. | Business names and façades shown in modern captures are not assumed to be the 2008 occupants. No new Brookshire’s, Dairy Queen, Subway or courthouse model. The route line continues east to connect to existing square art. |
| Schools | The school kits separate the visible period elementary façade, modern district facts, and other evidence from inferred massing. | No invented school interior, floorplan, or assumed exact historical playground installation. School kits are not part of the main road alignment. |

Useful cross-checks: [Comanche Chamber park overview](https://www.comanchechamber.org/explorecomanche), [Texas park-pool and restroom improvement filing](https://www.tdlr.texas.gov/TABS/Search/Print/TABS2022008713), [Comanche ISD contact and campus list](https://www.comancheisd.net/page/contact), and [the 2008–09 Texas Education Agency directory](https://tealprod.tea.state.tx.us/TEA.AskTED.TSD/TSDfiles/tsd2009/tagged/texas_school_directory_2008-09_tagged.pdf#page=90).

Route views: [2008 park loop](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=31.89246,-98.61494&heading=320&pitch=0&fov=85), [2025 park exit dip](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=31.894177,-98.621111&heading=306&pitch=0&fov=74), [2025 Dingwall approach](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=31.895214,-98.621428&heading=46&pitch=0&fov=85), [2025 West Central looking east at the highway split](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=31.897426,-98.615343&heading=90&pitch=0&fov=85). By-position Google links can snap to a different panorama/date; the dated captures referenced in the kit notes were checked when making the assets.

## Placement in the game

1. Use model metres and the documented GLB axes; no per-asset automatic scaling.
2. Start with the pavilion loop, the pool approach and the ballfield area. Use the placement JSON’s approximate station offsets, not as a survey.
3. Match crossing and overpass connectors using the fit metadata. The terrain, road brush surfaces and tree belts in the Blender scene are noncataloged context.
4. Run a player-height pass in the actual game after importing. The existing checks are static geometry probes; they do not configure the game’s collisions, joints, navmesh or routes.
