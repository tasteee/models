# Model Library Taxonomy

Use **Structures** as the browse label for buildings and building parts. It maps to the existing `architecture` category ID. **Infrastructure** stays separate and covers the shared systems and fixtures that connect and serve places.

This spec preserves Containers, Decoration, Furniture, Infrastructure, Kitchenware, Lighting, Office Supplies, Textiles, Vegetation, and Vehicles as primary categories. It also carries forward the other IDs in the published asset schema. This is the plan for building out the library. Category and subcategory examples describe intended coverage, including families that may already have models.

## Classification

Each model has one primary **category**, one or more **subcategories** from that category, and **tags** for details people may search or filter by. A **collection** can group models from any category around a set, a room, or a project. A Kitchen collection can contain a refrigerator, plates, a dining table, and food.

| Level | Role | Example |
| --- | --- | --- |
| Category | The main kind of object | Appliances |
| Subcategory | A recognizable model family | Fans |
| Tags | More specific descriptors that can recur across families | `box-fan`, `portable`, `freestanding` |
| Aliases | Alternative names, spellings, and common search phrases | `box fan`, `square fan` |
| Collection | A group of assets people can browse or use together | Summer Apartment |

## Primary categories

The group headings below organize this spec. Each table row is a primary category in its own right.

### Buildings and public space

| Category | Subcategory families | Model examples |
| --- | --- | --- |
| Structures (`architecture`) | Buildings, walls, floors, ceilings, roofs, doors, windows, stairs, railings, columns, trim, built-in fixtures | House shells, sheds, storefronts, modular rooms, porch steps, sinks, toilets, tubs |
| Building Materials (`building-materials`) | Lumber, masonry, panels, tiles, roofing materials, hardware | Stacked boards, loose bricks, shingles, sheet goods, hinges |
| **Infrastructure** (`infrastructure`) | Roads, sidewalks, bridges, fences, barriers, traffic signals, utilities, public-space fixtures | Crosswalks, guardrails, hydrants, utility poles, bus shelters, bollards |
| Signage (`signage`) | Road signs, wayfinding, storefront signs, notices, labels | Stop signs, street-name signs, shop signs, trail markers |

### Interiors and household objects

| Category | Subcategory families | Model examples |
| --- | --- | --- |
| **Furniture** (`furniture`) | Seating, beds, tables, desks, shelving, cabinets, dressers, media storage, outdoor furniture | Sofas, nightstands, benches, TV stands, wardrobes |
| **Decoration** (`decoration`) | Mirrors, frames, vases, ornaments, seasonal decor, displays | Empty picture frames, garlands, mantel ornaments, decorative shelf arrangements |
| Art (`art`, new) | Paintings, prints, sculpture, murals, installations | Framed artwork, canvas paintings, statues, gallery pieces |
| **Lighting** (`lighting`) | Floor lamps, table lamps, ceiling lights, wall lights, streetlights, candles, portable lights | Pendants, sconces, desk lamps, streetlights, lanterns |
| **Textiles** (`textiles`) | Rugs, curtains, blankets, pillows, upholstery accessories, bedding, linens | Floor rugs, throw pillows, duvets, towels, tablecloths |
| **Containers** (`containers`) | Boxes, baskets, crates, bins, bottles, jars, general packaging | Moving boxes, storage totes, empty jars, shipping crates |
| **Kitchenware** (`kitchenware`) | Cookware, bakeware, utensils, tableware, drinkware, food storage | Skillets, mixing bowls, mugs, forks, lunch containers |
| Appliances (`appliances`) | Refrigerators, cooking appliances, dishwashers, washers, dryers, small appliances, fans, air conditioning, cleaning appliances | Fridges, stoves, microwaves, box fans, window AC units, outdoor condensers, vacuums |
| Household Supplies (`household-supplies`, new) | Cleaning supplies, laundry accessories, bathroom accessories, disposable supplies | Mops, detergent, ironing boards, toilet brushes, paper towel rolls |
| Food & Drink (`food-and-drink`) | Produce, ingredients, prepared meals, snacks, desserts, beverages, packaged groceries | Apples, bread, coffee, cereal boxes, soda cans |
| **Office Supplies** (`office-supplies`) | Stationery, books, desk organizers, classroom supplies, presentation supplies | Notebooks, binders, pencils, folders, whiteboards, book arrangements |
| Personal Items (`personal-items`) | Bags, luggage, cosmetics, grooming, hygiene, everyday carry | Backpacks, suitcases, makeup, toothbrushes, keyrings |

### Technology, work, and recreation

| Category | Subcategory families | Model examples |
| --- | --- | --- |
| Electronics (`electronics`) | Televisions, game consoles, phones, computers, displays, audio equipment, cameras, networking, point-of-sale devices, accessories | CRTs, flat-screen TVs, Xbox consoles, controllers, cell phones, speakers, routers |
| Tools (`tools`) | Hand tools, power tools, measuring tools, gardening tools, workshop equipment | Hammers, drills, tape measures, rakes, clamps, sawhorses |
| Machinery (`machinery`) | Engines, industrial equipment, agricultural equipment, mechanical systems | Standalone engines, shop presses, conveyors, pumps, stationary farm machinery |
| Medical Equipment (`medical-equipment`, new) | Examination equipment, mobility aids, hospital equipment, first-aid equipment | Exam tables, wheelchairs, hospital beds, first-aid kits |
| Musical Instruments (`musical-instruments`, new) | Guitars and basses, keyboards and pianos, bowed strings, brass, woodwinds, drums, percussion, instrument accessories | Acoustic guitars, upright pianos, violins, trumpets, drum kits, stands, cases |
| Toys & Games (`toys`) | Plush toys, figures, building toys, board games, puzzles, arcade machines | Teddy bears, action figures, blocks, chess sets, pinball cabinets |
| Sports & Recreation (`sports-and-recreation`) | Sports equipment, exercise equipment, camping, fishing, playground equipment | Basketballs, nets, dumbbells, tents, fishing rods, swings |
| Weapons & Armor (`weapons-and-armor`, new) | Swords, shields, armor, fictional weapons, display accessories | Fantasy swords, shields, armor sets, stylized game props, display racks |

### People, nature, and transport

| Category | Subcategory families | Model examples |
| --- | --- | --- |
| Characters (`characters`, new) | People, character archetypes, fictional humanoids, mannequins | Town residents, shopkeepers, stylized characters, display mannequins |
| Clothing (`clothing`) | Tops, bottoms, dresses, underwear, outerwear, uniforms, sleepwear, footwear, headwear, wearable accessories | Shirts, jeans, dresses, bras, panties, coats, pajamas, boots, hats, jewelry |
| **Vegetation** (`vegetation`) | Trees, shrubs, flowers, grasses, houseplants, vines, succulents, ground cover, crops | Oaks, roses, potted aloes, ivy, wheat, vegetable plants |
| Animals (`animals`) | Mammals, birds, fish, reptiles, amphibians, insects, other invertebrates | Cats, cows, squirrels, pigeons, trout, turtles, frogs, butterflies |
| Terrain (`terrain`) | Ground modules, slopes, cliffs, water surfaces, shorelines | Outdoor ground tiles, embankments, stream sections, cliff modules |
| Natural Objects (`natural-objects`) | Rocks, logs, branches, shells, geological formations | Loose boulders, fallen branches, driftwood, seashells |
| **Vehicles** (`vehicles`) | Cars, trucks, emergency vehicles, buses, motorcycles, bicycles, trailers, boats, aircraft, rail vehicles | Sedans, fire trucks, vans, cargo trailers, canoes, helicopters, locomotives |

Use `miscellaneous` as a legacy fallback. When a model lands there during planning, look for a suitable family in an existing category or review whether the missing family justifies a new category.

## Tags and common placement decisions

- Use the exact `ChatGPT` tag for models authored by ChatGPT, including their published metadata copies. Do not add it to third-party assets or models made by other agents. This creator tag was added in taxonomy v3; older taxonomy versions remain valid for unchanged assets.

- Use the exact `low-poly` tag for an asset intentionally authored and verified against its low-poly budget. Apply it to the primary mesh, not just to a lightweight LOD; there is no universal triangle cutoff across asset categories. The tag was added in taxonomy v2; unmodified v1 records remain valid.

- Use the exact `claude` tag on every asset that Claude (Anthropic) built, so the library shows who made what. Leave it off assets made by other agents or by hand. The tag was added in taxonomy v4; records on older taxonomy versions remain valid.

- Use tags for details such as form (`box-fan`, `flip-phone`), placement (`wall-mounted`, `countertop`), style or era (`mid-century`, `1990s`), setting (`laundromat`, `classroom`), or pose and presentation (`folded`, `hanging`, `rigged`). The metadata has dedicated fields for information such as materials and colors.
- Use aliases for search terms such as `fridge`, `cell phone`, and `game system`. Use collections for themes such as Dorm Room, Music Studio, or Corner Store.
- Put a TV stand under Furniture, a TV under Electronics, and a box fan under Appliances. A room collection can carry all three.
- Put everyday dishes and pans under Kitchenware, a refrigerator under Appliances, a mop under Household Supplies, and the hamper that holds the laundry under Containers.
- Put dresses under Clothing → Dresses and bras and panties under Clothing → Underwear. Use tags such as `sundress`, `bra`, `briefs`, `folded`, or `hanging` for details.
- Put individual artwork under Art when the artwork is the asset. Use Decoration for empty frames and styled decorative arrangements. Preserve the existing classification on published models.
- Put loose rocks under Natural Objects, terrain-forming cliffs under Terrain, fruit on the tree under Vegetation, and harvested fruit under Food & Drink.
- Put a farm tractor under Vehicles and a stationary grain auger under Machinery. Put a bus shelter under Infrastructure, a modular shed under Structures, and a standalone bus-stop sign under Signage.

## Initial buildout

Start with common items across several families, then add variants by era, style, size, or use. Room and scene collections give each wave a practical target.

| Collection | First models to consider |
| --- | --- |
| Living room electronics | Flat-screen and CRT TVs, game console, controller, remote, a pair of speakers |
| Kitchen and laundry | Fridge, stove, microwave, washer, dryer, dish set, detergent bottle, hamper |
| Apartment cooling | Box fan, pedestal fan, window AC, wall-mounted mini split, outdoor condenser |
| Bedroom and closet | Hanging dress, folded shirts, bras and panties, shoes, storage boxes, mirror |
| Music room | Acoustic guitar, electric guitar, bass, upright piano or keyboard, drum kit, stands, cases, amp |
| Neighborhood life | Cat, dog, squirrel, common bird, mailbox, bus shelter, shop sign |
| Workshop and playroom | Hand tools, ladder, workbench, plush toy, board game, sports ball |

The [Complete Asset Agent Kit](complete-asset-agent-kit.md) and [published asset schema](published-asset.schema.json) govern metadata validation. Register a new category or subcategory in the taxonomy before publishing models that use it. The categories labeled `new` here are proposed IDs for that implementation.
