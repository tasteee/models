# Restaurant Read Kit

Nine low-poly fixtures for a period-neutral small counter-service restaurant: a back-to-back booth, diner chair, pedestal table, soda fountain, condiment pumps, tabletop caddy, order/pickup counter, three-panel menu, and flat-top griddle.

- GLB units are meters: +Y up, +Z front. Floor and tabletop origins are centered. The menu board's wall mount is at the wall face. Keep the doorway and clear circulation paths free of props.
- The opposing booth seats and the loose diner chair have named seat anchors. The table is 30 in high; the order counter is 36 in. The faucet and condiment spout markers are placement aids, not scripted appliances.
- The menu's `menu-artwork` material uses a horizontal atlas of three equal columns. The soda machine's `fountain-artwork` material uses one full panel. The sample menu illustration is not baked into the GLB.
- The floor fixtures have simple solid box collider records. The layout test uses those conservative boxes and a 45 cm player capsule. The game itself and its interaction logic are unchanged.
- Static assets, no live light, heat, liquid, food, sound, or animations. Each primary mesh is tagged `low-poly` and `ChatGPT`.
