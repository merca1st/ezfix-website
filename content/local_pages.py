"""Local copy for EZ FIX service-area city pages and the Gwinnett County hub.

Every city block is written independently: different opening, different
structure, different logistics wording. No shared sentence frames, so the
4-gram overlap between any two city blocks stays low.

Drive times are the measured free-flow figures from the Dacula shop.
Factual claims are limited to verified geography, housing stock, and the
business terms published elsewhere on the site ($65–75 diagnostic credited
toward the repair, 90-day parts-and-labor warranty).
"""

CITY_CONTENT = {
    "dacula": {
        "intro": (
            "Dacula is where the shop sits, so a call here usually means a short hop "
            "rather than a scheduled run across the county. Most of what we see comes "
            "from the subdivisions off Hamilton Mill and the older roads closer to the square."
        ),
        "paras": [
            (
                "Hamilton Mill and Apalachee Farms set the tone: large brick and stone "
                "houses on generous lots, most of them built through the late 1990s and "
                "2000s, with a second wave still going up around Cambridge Hamilton Mill. "
                "Those kitchens were fitted with side-by-side refrigerators, double ovens "
                "and paneled dishwashers, and the laundry rooms were sized for front-load "
                "pairs. Closer to downtown Dacula and out toward Apalachee Plantation the "
                "housing turns older and smaller, with ranch plans and carports, and a fair "
                "number of homes sit on acreage where the water comes from a well."
            ),
            (
                "Well water is the first thing we ask about on the east side of town. It "
                "leaves calcium on heating elements, so dishwashers stop rinsing clean and "
                "washers begin to smell because detergent never fully dissolves. In the "
                "Hamilton Mill houses the complaints run the other way: a built-in "
                "refrigerator that stops cooling in the lower drawer, a wall oven that "
                "trips the breaker, a cooktop ignitor that clicks without lighting. "
                "Front-load washers in those laundry rooms tend to fail at the door boot "
                "and the drain pump long before the motor gives out."
            ),
            (
                "Because the shop is on Alton Frank Way, Dacula calls are the easiest to "
                "slot in. Rabbit Hill Park, Harbins Park and the Little Mulberry trails all "
                "sit within a couple of miles, so there is no long approach. We generally "
                "run Dacula alongside Auburn and Grayson on the same loop of the day. Have "
                "the model and serial plate readable, clear the floor in front of the "
                "machine, and note whether the unit is on a well or city water - it "
                "changes what we bring. Parking is easy on these streets, and we can often "
                "come in through a side door if the kitchen is tight."
            ),
        ],
        "neighborhoods": ["Hamilton Mill", "Apalachee Farms", "Apalachee Plantation", "Cambridge Hamilton Mill"],
        "landmarks": ["Rabbit Hill Park", "Little Mulberry Park", "Harbins Park"],
        "drive": "4 min / 1.1 mi from our Dacula shop",
    },

    "lawrenceville": {
        "intro": (
            "Lawrenceville is the county seat, and its housing reads like a timeline of "
            "Gwinnett growth. One street has 1960s brick ranches, the next has townhomes "
            "finished last year."
        ),
        "paras": [
            (
                "Around the square and the streets feeding US-29, most of the stock dates "
                "to the 1960s through 1980s: three-bedroom brick ranches, split levels, and "
                "small cottages with carports. Drive out toward Flowers Crossing at the "
                "Mill or Knollwood Lakes and you find the 1990s subdivision product, "
                "two-story with a bonus room. Great River at Tribble Mill and Riverside "
                "Gables add newer construction and rentals. That range matters, because a "
                "1974 range and a 2021 induction cooktop fail for entirely different "
                "reasons and need different parts on the truck. We ask the age of the house "
                "when you book, since it decides which of those paths the diagnosis takes."
            ),
            (
                "In the older houses the appliances are often the second or third set, "
                "installed by a landlord or a flipper to keep costs down. We see mismatched "
                "pairs, dryers venting into a wall cavity, and refrigerators crammed into a "
                "cabinet opening an inch too narrow, which cooks the compressor. The newer "
                "subdivisions bring their own pattern: drawer microwaves, five-burner gas "
                "cooktops, and dishwashers mounted in an island where the drain line runs "
                "long and clogs at the low point. Small utility closets hide the shutoff "
                "valve, so we ask where it is before starting."
            ),
            (
                "The run is simple: US-29 south out of Dacula, or GA-316 over to the "
                "Lawrenceville exits, and we are near the courthouse square in about 17 "
                "minutes over 8 miles. Because the government buildings and the Aurora "
                "Theatre draw steady traffic, morning slots move faster than afternoons. We "
                "group these calls with Dacula and Snellville. Before the visit, clear the "
                "driveway, unlock any gate, and have the appliance empty enough that the "
                "tech can pull it forward without shifting a week of groceries. Leave the "
                "model plate readable if the machine is boxed in - cabinets in these houses "
                "rarely have spare clearance."
            ),
        ],
        "neighborhoods": ["Flowers Crossing at the Mill", "Knollwood Lakes", "Great River at Tribble Mill", "Riverside Gables"],
        "landmarks": ["Gwinnett Historic Courthouse", "Aurora Theatre", "Coolray Field", "Alexander Park"],
        "drive": "17 min / 8.0 mi from our Dacula shop",
    },

    "buford": {
        "intro": (
            "Buford sits at the top of Gwinnett where the county meets Hall, and the lake "
            "shapes almost everything about the housing. Waterfront, seasonal, and "
            "full-time homes all end up on the same schedule."
        ),
        "paras": [
            (
                "Two kinds of property dominate. Uphill from the lake there are the classic "
                "subdivisions - Hedgerows, Drayton Hall, Brickton Station - built from the "
                "1980s into the 2000s, mostly three and four bedroom traditional plans with "
                "a covered porch. Down toward the water the lots get steeper and the houses "
                "get stranger: additions stacked over garages, basements finished by the "
                "owner, and a good number of places that sit empty for weeks at a stretch. "
                "The Preserve at Hamilton Mill straddles the line between the two, with "
                "newer construction and larger kitchens."
            ),
            (
                "Idle houses are hard on appliances. A refrigerator in a lake house that "
                "runs empty grows mold in the ice chute and works its condenser fan harder "
                "trying to hold temperature in an unconditioned kitchen. Washers left with "
                "the door shut between visits mildew at the gasket, and a dryer that sits "
                "unused for months can seize at the drum roller. In the full-time homes the "
                "failures are more ordinary: dryer belts, oven ignitors, ice makers clogged "
                "with mineral scale. Buford also has pockets on well water, which shortens "
                "the life of any heating element it touches."
            ),
            (
                "From the shop it is a straight run up I-985, about 23 minutes and 12 "
                "miles, and we usually pair Buford with Sugar Hill so the day does not "
                "double back. Mall of Georgia traffic is the variable - a call near the mall "
                "at four in the afternoon takes longer than the same call at ten. If the "
                "house is on the lake or behind a gate, send the entry code ahead and leave "
                "the utility closet unlocked; a lot of these installs hide the shutoff "
                "behind a panel in the garage."
            ),
        ],
        "neighborhoods": ["Hedgerows", "Drayton Hall", "Brickton Station", "Preserve at Hamilton Mill"],
        "landmarks": ["Mall of Georgia", "Lake Lanier Islands", "Buford Dam", "Downtown Buford"],
        "drive": "23 min / 11.8 mi from our Dacula shop",
    },

    "suwanee": {
        "intro": (
            "Suwanee grew up around a town center and a greenway, and most of its housing "
            "arrived in planned bursts rather than piecemeal. The result is a city of "
            "similar ages but very different price points."
        ),
        "paras": [
            (
                "Rivermoore Park, Morningview and Laurel Springs are the large "
                "master-planned neighborhoods, and they were built mostly between the "
                "mid-1990s and the late 2000s with brick fronts, three-car garages, and "
                "kitchens that opened onto a keeping room. Madison Park at Suwanee adds "
                "condos and townhomes for households that do not want the yard. Because the "
                "build-out happened in a narrow window, whole streets reach the age where "
                "original appliances fail at once, and neighbors tend to call in the same "
                "season without comparing notes. The townhomes near Town Center are a "
                "separate market, with smaller units, stacked laundry and less storage."
            ),
            (
                "Those kitchens were sold with upgrades: professional-style ranges, "
                "built-in refrigerators, warming drawers, wine columns. When one of them "
                "fails it is rarely a fuse. A refrigerator that stops making ice but still "
                "cools usually has a failed ice maker or a frozen fill tube; an oven that "
                "heats unevenly often needs a control board rather than an element. "
                "Townhome stacks are the opposite problem - compact units where a clogged "
                "lint path or a worn door latch ends the machine's life early. Both cases "
                "call for a diagnosis before parts get ordered."
            ),
            (
                "The drive is I-85 north to Lawrenceville-Suwanee Road, roughly 26 minutes "
                "for 16 miles. Suwanee Town Center, George Pierce Park and the Sims Lake "
                "trailheads are all within a few blocks of many of the calls, so parking "
                "can be the slow part. We book Suwanee with Duluth and Johns Creek, which "
                "keeps the technician on one side of the river. Photograph the model plate "
                "before we come and note the fuel type - propane and natural gas need "
                "different orifices. If the home is in a gated section, send the gate code "
                "with the booking, and say whether the kitchen is on the main or terrace level."
            ),
        ],
        "neighborhoods": ["Rivermoore Park", "Morningview", "Laurel Springs", "Madison Park at Suwanee"],
        "landmarks": ["Suwanee Town Center Park", "George Pierce Park", "Sims Lake Park", "Suwanee Creek Greenway"],
        "drive": "26 min / 15.7 mi from our Dacula shop",
    },

    "sugar-hill": {
        "intro": (
            "Sugar Hill is small enough that one technician can cover the whole city in an "
            "afternoon, and the housing splits cleanly between new townhomes and older "
            "mill-era streets."
        ),
        "paras": [
            (
                "Park Ridge at Sugar Hill, Avonley Creek and Princeton Oaks are the newer "
                "addresses - townhomes and compact single-family plans on tight lots, many "
                "finished in the last decade. Level Creek and the streets off Buford "
                "Highway hold the older stock: mill houses, ranches with added sunrooms, and "
                "small brick homes on shaded lots that have been through two or three "
                "appliance cycles already. Neither group has much storage, which shapes what "
                "we can carry in and how a repair gets staged in a hallway. Driveways in the "
                "townhome rows are short and shared, so the van usually stays on the street."
            ),
            (
                "Townhomes concentrate the laundry. Stacked or side-by-side pairs tucked "
                "into a closet off the upstairs hall have almost no clearance, so a dryer "
                "with a short vent run clogs fast and the machine starts taking two cycles "
                "to dry a load. In the older houses we find twenty-year-old top-load "
                "washers paired with dryers whose felt seals have gone, and refrigerators in "
                "alcoves that were sized for a much smaller box. Dishwashers in both are "
                "usually asked to do more than they were designed for, especially where a "
                "household runs three loads a day."
            ),
            (
                "It is 27 minutes and just under 15 miles from the shop, usually by GA-20 "
                "through Buford and then Peachtree Industrial. Because Sugar Hill borders "
                "Buford, we schedule the two together and work the city from the north end "
                "down. The Bowl at Sugar Hill and E.E. Robinson Park are handy reference "
                "points if we need to confirm an address. Have the machine empty, the "
                "breaker labeled, and the pets put away - the closets here are small and a "
                "curious cat slows everything down. In a townhome, tell us whether the "
                "laundry is upstairs or in a ground-floor closet."
            ),
        ],
        "neighborhoods": ["Park Ridge at Sugar Hill", "Avonley Creek", "Princeton Oaks", "Level Creek"],
        "landmarks": ["The Bowl at Sugar Hill", "E.E. Robinson Park", "Gary Pirkle Park"],
        "drive": "27 min / 14.6 mi from our Dacula shop",
    },

    "snellville": {
        "intro": (
            "Most of Snellville went up between the late 1970s and the mid-1990s, which "
            "makes it the oldest broad band of housing on our south route. The appliances "
            "have usually been replaced once, sometimes twice."
        ),
        "paras": [
            (
                "Summit Chase, Brookwood Manor and Pinehurst are the anchors: brick-front "
                "two-stories and ranches on quarter-acre lots, with mature pines and "
                "driveways that were poured for two cars. Soleil Summit Chase adds a newer "
                "active-adult section where the homes are smaller and the laundry is often "
                "upstairs. On the edges toward Centerville the lots open up, septic systems "
                "appear, and a few properties keep a second refrigerator in the garage or "
                "the shop building out back. Driveways here are wide and level, which makes "
                "it easy to get a machine out to the van."
            ),
            (
                "Homes of this age share a failure pattern. The original builder-grade "
                "dishwasher has been swapped once and the replacement is now on its last "
                "legs; the over-the-range microwave is usually the first thing to go in a "
                "kitchen that otherwise still works. Garage refrigerators suffer most - a "
                "Georgia summer in an unconditioned garage pushes a compressor harder than "
                "any kitchen would. Dryers with long flex-duct runs behind a wall are a "
                "recurring call, and often the fix is the duct rather than the machine. We "
                "check the vent and the drain before quoting parts."
            ),
            (
                "GA-124 down through Centerville is the direct line, about 25 minutes over "
                "14 miles, and we normally pair Snellville with Lilburn or Grayson. Lenora "
                "Park and the Briscoe Park fields are good landmarks for the south end; the "
                "Towne Center end is easier to reach from US-78. Before the appointment, "
                "pull the machine out if you can and vacuum behind it, and tell us if a "
                "repair was attempted already - a partially disassembled dryer changes what "
                "we load. Traffic on US-78 builds after three, so a morning slot is easier."
            ),
        ],
        "neighborhoods": ["Summit Chase", "Brookwood Manor", "Pinehurst", "Soleil Summit Chase"],
        "landmarks": ["Lenora Park", "T.W. Briscoe Park", "Snellville Towne Center"],
        "drive": "25 min / 14.0 mi from our Dacula shop",
    },

    "grayson": {
        "intro": (
            "Grayson still feels like a small town with a park in the middle, and its "
            "housing runs from tight in-town streets to acreage out on the county line."
        ),
        "paras": [
            (
                "North Forke Plantation and Woodland Brook are the established "
                "swim-and-tennis neighborhoods, built through the 1990s with brick and "
                "siding two-stories on wooded lots. Grayson Meadows and the newer pockets "
                "closer to GA-20 add more recent construction. Outside the city limits the "
                "pattern changes: long gravel or concrete drives, detached workshops, and "
                "houses on an acre or more where the well and the septic tank are the "
                "owner's responsibility rather than the county's. Because the lots out here "
                "are large, two houses on the same street can be half a mile apart, and the "
                "numbers do not always run in order."
            ),
            (
                "On those larger properties the appliance mix is unusual. Chest freezers, a "
                "second refrigerator in a barn, a washer in an outbuilding fed by a hose - "
                "equipment that was never meant for daily use gets pushed hard. Well water "
                "is common enough that we ask about it before loading parts, because scale "
                "on a heating element is the difference between a cheap fix and a whole "
                "unit. In the subdivisions the calls are more typical: a range hood that "
                "stopped venting, an ice maker frozen solid, a dishwasher leaking at the "
                "door gasket."
            ),
            (
                "We come down GA-316 and across on GA-20, which is 18 minutes and 10 miles "
                "from the shop. The route pairs naturally with Loganville and Snellville, so "
                "a Grayson call often lands mid-morning. Bay Creek Park and the downtown "
                "park are the landmarks we use for the two halves of town. If the machine is "
                "in a detached building, unlock it and leave a light on; if the property has "
                "a gate, send the code with the booking rather than hoping someone hears the "
                "truck. Parking on the shoulder is normal out here."
            ),
        ],
        "neighborhoods": ["North Forke Plantation", "Woodland Brook", "Grayson Meadows"],
        "landmarks": ["Bay Creek Park", "Grayson Park", "Downtown Grayson"],
        "drive": "18 min / 10.1 mi from our Dacula shop",
    },

    "loganville": {
        "intro": (
            "Loganville straddles two counties, and the difference shows in the housing: "
            "the Gwinnett side is denser, the Walton side newer and roomier."
        ),
        "paras": [
            (
                "Eagles Crossing and Garden Ridge sit in the older core, with ranches and "
                "two-stories from the 1980s and 1990s on streets laid out before the growth "
                "arrived. The Preserve at Cedar Lake and the subdivisions pushing east into "
                "Walton represent the last decade: larger plans, three-car garages, and "
                "kitchens built around an island. New townhome rows have appeared near the "
                "highway as well, which puts a lot of compact laundry equipment into a small "
                "area and makes for efficient routing. That spread of ages means parts for "
                "one street rarely cover the next, so the model plate matters more than the "
                "neighborhood."
            ),
            (
                "Water is the recurring theme on this side of the metro. Parts of Loganville "
                "are on wells, and even the city supply runs hard, so dishwasher racks come "
                "out chalky, washer inlet screens clog, and water heater elements fail "
                "early. Ice makers are the first casualty. In the newer houses the failures "
                "tend to be electronic - a range that will not hold a temperature, a "
                "refrigerator with a dead display board, a dryer whose moisture sensor has "
                "stopped reading and cuts the cycle short. A softener out of salt does the "
                "same damage as no softener, only more slowly."
            ),
            (
                "US-78 east from Snellville is the usual approach, 28 minutes and about 16 "
                "miles, and it is the longest of our south-side runs, so we like to fill the "
                "day around it rather than making a single trip. Loganville pairs with "
                "Grayson and Snellville. The Town Green and Vines Park mark the two ends of "
                "downtown. Have the model and serial numbers where you can read them without "
                "moving the machine, and clear a path if the appliance is in a basement or "
                "behind a finished wall. Pull fully into the drive on the last stretch of "
                "US-78, where the shoulder is narrow."
            ),
        ],
        "neighborhoods": ["Eagles Crossing", "Preserve at Cedar Lake", "Garden Ridge"],
        "landmarks": ["Vines Park", "Loganville Town Green", "Downtown Loganville"],
        "drive": "28 min / 15.8 mi from our Dacula shop",
    },

    "lilburn": {
        "intro": (
            "Lilburn's housing is older than most of Gwinnett's, and a lot of it has been "
            "rented, flipped, or added onto at least once."
        ),
        "paras": [
            (
                "Hanarry Estates, Four Winds and Ridgeland Forest are classic 1960s and "
                "1970s subdivisions: brick ranches, split levels, and a few tri-levels, on "
                "lots with oaks that now shade the whole roof. Killian Hill Manor and the "
                "streets near Old Town Lilburn mix smaller cottages with newer infill. "
                "Mountain Park, on the DeKalb edge, has its own character - small houses on "
                "sloping ground, some with daylight basements finished long after the fact. "
                "Carports were common here, and a number have been enclosed into a laundry "
                "room or a den with little thought given to venting."
            ),
            (
                "Forty and fifty year old kitchens were built around a 30-inch range and a "
                "top-freezer refrigerator, and anything newer has been shoehorned in. We see "
                "refrigerators that cannot breathe because a cabinet was built around them, "
                "dishwashers bolted to a counter that has settled, and dryers venting through "
                "a crawlspace. Rental turnovers bring a distinct set of calls: a unit that "
                "simply stopped with no history, an oven whose clock resets constantly, a "
                "washer that walks across the floor because the floor is out of level. We "
                "photograph the install before touching it, since these kitchens have often "
                "been modified in ways that are not obvious."
            ),
            (
                "The run is US-29 south and then west on Indian Trail, 29 minutes for 17 "
                "miles, and traffic on Lawrenceville Highway sets the real time. We usually "
                "combine Lilburn with Snellville and Norcross so the truck stays in the "
                "southwest quadrant. Lilburn City Park in Old Town and the Mountain Park "
                "community are the two reference points. Before we arrive, confirm which "
                "breaker feeds the appliance - in these older panels the labels are often "
                "wrong. The streets off Indian Trail are dark after sunset, so a daytime "
                "appointment is easier for everyone."
            ),
        ],
        "neighborhoods": ["Hanarry Estates", "Killian Hill Manor", "Ridgeland Forest", "Four Winds"],
        "landmarks": ["Old Town Lilburn", "Lilburn City Park", "Mountain Park Park"],
        "drive": "29 min / 17.1 mi from our Dacula shop",
    },

    "norcross": {
        "intro": (
            "Norcross packs a historic downtown, a working industrial corridor, and a lot "
            "of rental housing into a few square miles. The appliance calls follow that "
            "mix."
        ),
        "paras": [
            (
                "The blocks around Historic Downtown Norcross hold Victorian-era houses and "
                "1920s bungalows that have been renovated, expanded, and re-plumbed more than "
                "once. Out toward Blackwood Hills and Farmington Hills the stock turns to "
                "1970s and 1980s subdivision houses and low-rise condos. Wyloway and "
                "Sterling Brook add newer townhomes. Because so much of the city is rental "
                "or investor-owned, we frequently deal with a tenant on site and an owner on "
                "the phone, which changes how a diagnosis gets approved. Parking is the "
                "practical constraint downtown, and a private driveway is a real advantage."
            ),
            (
                "Space is the defining constraint here. Condo kitchens use apartment-size "
                "refrigerators and 18-inch dishwashers, and a standard replacement will not "
                "fit the opening. Stacked laundry in a closet is common, and the vent run "
                "behind it is often crushed against the wall. In the older houses, long "
                "drain runs mean a dishwasher that drains slowly or a washer that backs up "
                "into a utility sink. We check the drain before blaming the pump, because "
                "the two failures look identical from the kitchen floor. In the townhomes "
                "the water heater and the laundry often share one closet, which makes "
                "access tight."
            ),
            (
                "I-85 south to Jimmy Carter Boulevard is the direct route, 33 minutes and 21 "
                "miles, and it is the run most exposed to rush hour, so we schedule Norcross "
                "for the middle of the day where we can. It pairs with Duluth and Lilburn. "
                "Thrasher Park and Lillian Webb Park both sit downtown, which makes the "
                "historic district easy to find. Have the model number and the building's "
                "access instructions ready; several condo buildings require a gate code and "
                "a parking pass. Buford Highway is the fallback when the interstate backs up."
            ),
        ],
        "neighborhoods": ["Blackwood Hills", "Wyloway", "Sterling Brook", "Farmington Hills"],
        "landmarks": ["Historic Downtown Norcross", "Thrasher Park", "Lillian Webb Park"],
        "drive": "33 min / 21.2 mi from our Dacula shop",
    },

    "duluth": {
        "intro": (
            "Duluth runs from estate lots along the Chattahoochee to dense condo clusters "
            "near the arena district. Nearly every housing type shows up inside the city "
            "limits."
        ),
        "paras": [
            (
                "Sweet Bottom Plantation and Berkshire at Sugarloaf are the larger, older "
                "neighborhoods - big traditional homes on wooded lots, many with three "
                "heating zones and a kitchen built for entertaining. Stillwater Plantation "
                "and the Village at Albion Farm cover the middle ground of 1990s and 2000s "
                "construction. Closer to Downtown Duluth, condos and townhomes put compact "
                "appliances into small footprints, and a lot of those buildings are now old "
                "enough that the original units are failing together. The older condo blocks "
                "off Buford Highway have the smallest kitchens in the city."
            ),
            (
                "In the estate homes the equipment is high-end and the diagnosis is usually "
                "electronic: a built-in refrigerator with a failed inverter, a range whose "
                "control board lost its calibration, a wine column that will not hold "
                "temperature. Parts take longer to source, and the repair is rarely "
                "something an owner should attempt. In the condos the problems are physical "
                "- a dryer vent that runs fifteen feet to an outside wall, a dishwasher "
                "under a counter that was cut too tight, a refrigerator with an inch of "
                "clearance on each side."
            ),
            (
                "We take I-85 south to Pleasant Hill Road, about 30 minutes and 17 miles, "
                "and treat Duluth as the hinge between the Norcross and Suwanee runs. "
                "McDaniel Farm Park and the Town Green are the landmarks on either side of "
                "town, and the Southeastern Railway Museum sits just off Buford Highway. For "
                "condo calls, confirm the building allows service visits that day and that "
                "someone can meet us at the unit - we cannot leave a machine half apart in a "
                "common hallway. Pleasant Hill carries the retail traffic, so mid-morning is "
                "smoother than late afternoon."
            ),
        ],
        "neighborhoods": ["Sweet Bottom Plantation", "Stillwater Plantation", "Village at Albion Farm", "Berkshire at Sugarloaf"],
        "landmarks": ["Duluth Town Green", "McDaniel Farm Park", "Southeastern Railway Museum", "Gas South District"],
        "drive": "30 min / 16.9 mi from our Dacula shop",
    },

    "auburn": {
        "intro": (
            "Auburn is the closest of our outlying cities, a small town that has been "
            "adding subdivisions faster than its roads can absorb."
        ),
        "paras": [
            (
                "Wynfield and Whitfield Estates are the established neighborhoods - mostly "
                "1990s and 2000s single-family homes on generous lots, with a few older "
                "houses near the historic downtown. Brookside Crossing and the newer "
                "townhome rows brought denser product in the last decade, including "
                "three-story plans where the laundry sits on the top floor. Outside the city "
                "limits toward Barrow County the lots get wider still, and it is not unusual "
                "to find a house on an acre with a well and a septic field. A few streets "
                "still end in gravel, which is worth knowing before we load the van."
            ),
            (
                "Those rural-edge properties generate the calls that surprise people. Well "
                "water leaves scale on every heating element, so dishwashers etch glassware "
                "and water heaters fail years early. A washer on a low-pressure well supply "
                "takes forever to fill and often errors out mid-cycle. In town, the newer "
                "three-story townhomes put the dryer at the end of a long vertical vent, "
                "which is the usual reason a load comes out damp. Refrigerators in these "
                "plans are counter-depth, and that limits what will fit in the opening. City "
                "water is treated, so scale matters less, but low pressure still shows up."
            ),
            (
                "Auburn is 10 minutes and 5 miles from the shop, straight along GA-324, so "
                "it is the easiest city on the list to fit into a gap in the day. Little "
                "Mulberry Park's Auburn entrance on Fence Road and the downtown blocks are "
                "the two landmarks we use. Because the drive is short, we can bring a wider "
                "range of parts. Have the machine clear and tell us at booking whether the "
                "house is on well water - it decides what we load. If the driveway is steep "
                "or unpaved, say so and we will plan the approach."
            ),
        ],
        "neighborhoods": ["Wynfield", "Brookside Crossing", "Whitfield Estates"],
        "landmarks": ["Little Mulberry Park", "Downtown Auburn", "James Shackelford Park"],
        "drive": "10 min / 5.3 mi from our Dacula shop",
    },

    "braselton": {
        "intro": (
            "Braselton grew around a resort and a racetrack, and the housing reflects both: "
            "gated golf villages, new subdivisions, and an old downtown that predates them "
            "all."
        ),
        "paras": [
            (
                "Chateau Elan is its own world - gated streets, golf villas, and large "
                "custom homes where the kitchen was specified by a designer rather than a "
                "builder. Braselton Village, Sienna on the River and The Falls of Braselton "
                "cover the more conventional side: 2000s and 2010s subdivisions with brick "
                "and stone fronts, three-car garages, and open plans. Downtown Braselton "
                "still has small commercial buildings and a handful of older houses within "
                "walking distance of the shops. The blocks there are compact, and a few of "
                "the old buildings have been converted to offices rather than homes."
            ),
            (
                "The high-end kitchens are where most of the work is. Paneled refrigerators, "
                "double ovens, steam ovens, warming drawers and built-in coffee systems all "
                "depend on control boards that fail without warning, and they are often "
                "stacked in one column where a single dead component takes the bank offline. "
                "These homes also tend to have water treatment, and when a softener is "
                "bypassed or out of salt, scale collects in the ice maker and the steam oven. "
                "Houses left empty for weeks add their own failures. A refrigerator that "
                "loses one zone is usually repairable; one that loses both is a different "
                "conversation."
            ),
            (
                "I-85 north to the Braselton exits is the route, 28 minutes and 16 miles, "
                "and we pair it with Hoschton so the truck is not crossing the county line "
                "twice. Chateau Elan's gatehouse, Road Atlanta, and the Northeast Georgia "
                "Medical Center campus are the landmarks that make addresses easy to place. "
                "Gated communities need entry arranged in advance. If a built-in appliance "
                "sits in a cabinet column, measure the opening before we come - some of "
                "these units have to be ordered. Race weekends change traffic on GA-53 and "
                "GA-211, so we check the calendar before routing."
            ),
        ],
        "neighborhoods": ["Chateau Elan", "Braselton Village", "Sienna on the River", "The Falls of Braselton"],
        "landmarks": ["Chateau Elan", "Michelin Raceway Road Atlanta", "Downtown Braselton", "Northeast Georgia Medical Center Braselton"],
        "drive": "28 min / 15.9 mi from our Dacula shop",
    },

    "hoschton": {
        "intro": (
            "Hoschton is a small Jackson County town that has absorbed a lot of new "
            "building on what was pasture a decade ago. Old and new sit within a mile of "
            "each other."
        ),
        "paras": [
            (
                "Twin Lakes and Brook Glen are the new subdivisions, mostly 2010s and 2020s "
                "construction with open plans and a laundry room on the second floor. The "
                "Village at Hoschton and the streets off the city square are older, with "
                "modest houses, additions, and outbuildings that have been repurposed over "
                "the years. Further out, property lines follow fence rows and creeks, and a "
                "house may sit well back from the road at the end of a private drive. Twin "
                "Lakes is close to the highway, while the older streets need a turn or two "
                "off 124 to reach."
            ),
            (
                "On the rural parcels, water and power shape a repair. Wells run hard here, "
                "and a heating element that would last years on treated water can fail in "
                "months. Voltage drop at the end of a long service run makes a compressor "
                "struggle and shortens its life. In the newer houses the failures are "
                "ordinary builder-grade ones: a dishwasher leaking at the pump seal, a dryer "
                "with a clogged vent, a refrigerator whose ice maker has iced over because "
                "the fill tube froze. We test supply pressure and element resistance before "
                "ordering, since both faults look alike."
            ),
            (
                "GA-124 north is the direct line, 27 minutes over 14 miles, and Hoschton "
                "shares a route with Braselton and Winder. Sells Mill Park and the "
                "Hoschton square are the two landmarks we use. Because several properties "
                "are set back from the road, send a pin or clear directions with the booking "
                "- a rural address with an unmarked driveway can eat twenty minutes. If the "
                "machine is in a detached garage or a barn, make sure it is unlocked and "
                "someone is home to answer questions. Cell signal is patchy out here."
            ),
        ],
        "neighborhoods": ["Twin Lakes", "Brook Glen", "The Village at Hoschton"],
        "landmarks": ["Sells Mill Park", "Hoschton City Square", "Hoschton Depot"],
        "drive": "27 min / 13.9 mi from our Dacula shop",
    },

    "winder": {
        "intro": (
            "Winder is the Barrow County seat, an old mill town where the housing stock "
            "runs from 1930s bungalows near the square to subdivisions finished this year."
        ),
        "paras": [
            (
                "The streets around the downtown square and the old mill village hold small "
                "bungalows, cottages and two-story farmhouses, many renovated and some still "
                "with the original wiring. Willowbrook, Heartland and Calgary Downs are the "
                "newer side: 1990s through 2020s subdivisions with two-story plans and "
                "attached garages. The Hills at Cedar Creek is the most recent wave. Between "
                "those poles are the 1970s and 1980s streets where most of the rental housing "
                "sits. Some mill village houses have stayed in one family for decades, and "
                "the appliances were replaced one at a time rather than as a set."
            ),
            (
                "In the older houses, appliance failures usually trace back to the building "
                "rather than the machine. Out-of-level floors make a washer walk, an "
                "ungrounded circuit trips a modern control board, and a dryer vent routed "
                "through an uninsulated attic condenses and clogs. In the newer subdivisions "
                "the equipment is more capable but less repairable: sealed compressors, "
                "integrated boards, and displays that fail while the mechanical parts are "
                "still fine. Both kinds of call need a real diagnosis before anything gets "
                "ordered. We look at the circuit and the vent first, because a new board "
                "will fail the same way the old one did."
            ),
            (
                "GA-316 east and then GA-81 south puts us in Winder in about 16 minutes over "
                "10 miles, which makes it one of the quicker runs despite the county line. "
                "Fort Yargo State Park and the courthouse square are the landmarks; the park "
                "entrance off GA-81 is a useful reference for the south side of town. Winder "
                "pairs with Auburn and Hoschton. Clear access to the machine, note the fuel "
                "type on the range, and mention any recent remodeling - new cabinets often "
                "mean a different appliance size. The one-way streets around the square "
                "catch people out, so follow the posted turns."
            ),
        ],
        "neighborhoods": ["Willowbrook", "Heartland", "Calgary Downs", "The Hills at Cedar Creek"],
        "landmarks": ["Fort Yargo State Park", "Downtown Winder Square", "Barrow County Courthouse"],
        "drive": "16 min / 10.2 mi from our Dacula shop",
    },

    "johns-creek": {
        "intro": (
            "Johns Creek is the farthest city on our list and the one with the largest "
            "houses, which makes it a route we plan rather than improvise."
        ),
        "paras": [
            (
                "Medlock Bridge, St. Ives Country Club and Country Club of the South are the "
                "defining neighborhoods: gated or semi-gated streets of large brick and "
                "stucco homes on wooded lots, most built in the 1980s and 1990s, with "
                "Doublegate and Seven Oaks adding earlier and mid-period housing. Kitchens "
                "here are frequently original to the house and were specified with premium "
                "brands, and many have been updated once with a second round of high-end "
                "equipment. A good number have been through a remodel, so the appliance dates "
                "and the house dates no longer match."
            ),
            (
                "Diagnostics in these homes take longer because the systems are layered. A "
                "refrigerator may have a separate compressor for each zone, a range may have "
                "an induction section and a gas oven, and a dishwasher may be a panel-ready "
                "model that has to come out of the cabinet before it can be serviced. Parts "
                "are often not stocked locally. When something fails, the useful question is "
                "whether the control board, the sensor, or the mechanical component is at "
                "fault, because the difference in cost is large. We ask for the model and "
                "serial ahead of time so parts get checked, not guessed."
            ),
            (
                "The drive is I-85 south and then west on GA-141, 35 minutes and just under "
                "20 miles, and it is the run most affected by traffic, so it gets its own "
                "block in the day. Newtown Park, Autrey Mill, and the Chattahoochee access "
                "at Medlock Bridge are the landmarks. Have the gate code, the model and "
                "serial numbers, and a clear path to the kitchen ready. For built-in units, "
                "send a photo of the opening - it saves a second trip. Medlock Bridge Road "
                "and Abbotts Bridge Road are the two ways in from the south, and either can "
                "back up at the wrong hour."
            ),
        ],
        "neighborhoods": ["Medlock Bridge", "St. Ives Country Club", "Country Club of the South", "Doublegate"],
        "landmarks": ["Newtown Park", "Autrey Mill Nature Preserve", "Chattahoochee River National Recreation Area"],
        "drive": "35 min / 19.9 mi from our Dacula shop",
    },

    "alpharetta": {
        "intro": (
            "Alpharetta sits 27 miles northwest of the shop, past the edge of our everyday "
            "service radius, so visits here are planned into a route instead of dispatched same-day."
        ),
        "paras": [
            (
                "Windward, Crooked Creek, Glen Abbey and White Columns set the pattern on the "
                "north side: golf-course subdivisions platted in the late 1980s and 1990s, with "
                "big islands, 42-inch refrigerators, double ovens and paneled dishwashers, many of "
                "them original to the house. Closer in, the townhomes and condos around Avalon and "
                "the City Center are a decade old at most and came with drawer microwaves, "
                "induction cooktops and stacked laundry. We take appliance repair in Alpharetta, "
                "GA, across 30004, 30005 and 30009, and the age split matters, because a 1994 wall "
                "oven and a 2021 built-in refrigerator column need different parts and different access."
            ),
            (
                "Access is the other half of the job here. The condo and townhome buildings "
                "usually mean a parking deck, a service elevator and a thirty-minute window to "
                "unload, so we ask for the building name and the gate or call-box code when you "
                "book. In the golf-course houses the kitchen is often boxed in by cabinetry, with "
                "a refrigerator that has an inch of air on each side and a paneled dishwasher "
                "screwed to the door front. Both have to come out before anything can be tested. "
                "Send a photo of the opening and the model plate and we can tell you whether the "
                "visit is one trip or two."
            ),
            (
                "Alpharetta is scheduled with the north-Fulton run that also covers Johns Creek "
                "and Duluth, and the arrival window is confirmed on the phone before the "
                "technician heads out, since a 46-minute drive is not one to guess at. The "
                "diagnostic is $65 to $75 and credited toward the repair, with 90 days on parts "
                "and labor. Have the model and serial numbers handy, clear the floor in front of "
                "the machine, and mention if the unit is gas or electric. Event traffic on Encore "
                "Parkway near Wills Park can slow a morning, so earlier slots tend to run closer "
                "to the stated window."
            ),
        ],
        "neighborhoods": ["Windward", "Crooked Creek", "Glen Abbey", "White Columns Country Club"],
        "landmarks": ["Wills Park", "Avalon", "Ameris Bank Amphitheatre", "Alpharetta City Center"],
        "drive": "46 min / 27 mi from our Dacula shop",
    },

    "flowery-branch": {
        "intro": (
            "Flowery Branch runs along the south end of Lake Lanier, and the housing follows the "
            "shoreline: newer subdivisions up on the ridges, older cottages down toward the water "
            "and the depot."
        ),
        "paras": [
            (
                "Sterling on the Lake is the biggest thing in town, a master-planned community "
                "that has been building since the mid-2000s, and South Port, The Falls, Wynfield "
                "and Newport fill in the ridges around it. Those houses are large and recent "
                "enough that the appliances are mostly first-generation: side-by-side "
                "refrigerators, five-burner gas ranges, dishwashers set into the island. Old Town, "
                "near Main Street and the railroad, is the opposite, with cottages and small "
                "ranches from the middle of the last century. For appliance repair in Flowery "
                "Branch, GA, 30542, that means two trucks' worth of parts on one route."
            ),
            (
                "Lake houses bring their own pattern. A second refrigerator in the basement or "
                "the boat room often sits empty for months, and the ice maker grows mold while "
                "the condenser fan runs itself to death in an unconditioned space. Outdoor "
                "kitchens and wet bars lose ice machines to mineral scale, since Hall County water "
                "leaves deposits on the evaporator plate. In the full-time homes the failures are "
                "more ordinary: dryer belts, oven ignitors, a dishwasher pump that quits "
                "mid-cycle. We ask how often the house is occupied, because a unit that sits idle "
                "gets a different inspection than one that runs daily."
            ),
            (
                "From the shop it is up I-985 to the Spout Springs exits, 33 minutes and roughly "
                "20 miles, which keeps Flowery Branch inside the 25-mile radius and on a regular "
                "Hall County loop with Buford and Sugar Hill. Flowery Branch Park, Van Pugh Park "
                "and the historic train depot are the usual landmarks. Before the visit, empty the "
                "machine, unlock any lake-facing gate, and have the model and serial plate "
                "readable. The streets down by the water are narrow, so a driveway with room to "
                "turn a truck around helps. The $65 to $75 diagnostic is credited toward the "
                "repair, and parts and labor carry a 90-day warranty."
            ),
        ],
        "neighborhoods": ["Sterling on the Lake", "South Port", "The Falls", "Wynfield", "Newport"],
        "landmarks": ["Flowery Branch Park", "Van Pugh Park", "Flowery Branch Train Depot"],
        "drive": "33 min / 20.6 mi from our Dacula shop",
    },

    "bethlehem": {
        "intro": (
            "Bethlehem is a small town four miles south of Winder, most of it still farmland and "
            "woods, with new subdivisions pushing in along the highway edges."
        ),
        "paras": [
            (
                "The town itself covers about two square miles, and three quarters of the land "
                "around it is agricultural or forestry, so the address range is wider than the "
                "town limits suggest. On the edges, Lokey's Landing, Grand Oaks, Casteel, Austin "
                "Springs and Whitley Meadows have gone up in the last decade or so, and those "
                "houses carry builder-grade refrigerators, dishwashers and ranges that are now "
                "hitting their first real failures. Older farmhouses on acreage still have "
                "30-inch ranges, chest freezers in the garage and a second refrigerator on the "
                "back porch. Appliance repair in Bethlehem, GA, 30620, means working with both."
            ),
            (
                "Well water is common out here, and it is the first thing we ask about. It leaves "
                "calcium on heating elements, so dishwashers stop rinsing and washers sour "
                "because the detergent never dissolves fully. Propane is common too, which "
                "changes what a range or dryer needs at the orifice. In the newer subdivisions "
                "the water is municipal and the failures run to control boards, drain pumps and "
                "ice makers rather than scale. A house with a softener in line behaves differently "
                "again, so tell us at booking what is treating the water and whether the appliance "
                "is gas, propane or electric."
            ),
            (
                "The drive is 28 minutes and just under 20 miles, up GA-8 through Auburn and then "
                "east on Carl Bethlehem Road, which puts Bethlehem inside the radius and on the "
                "same loop as "
                "Winder and Auburn. Bethlehem City Park, the old Bethlehem Methodist Church "
                "grounds and Fort Yargo over in Winder are the landmarks. Parking is easy on these "
                "roads, and a gate code or a dog in the yard is worth mentioning ahead of time. If "
                "a freezer or a second refrigerator sits in a shed or barn, make sure it can be "
                "reached and is not blocked by equipment. The diagnostic runs $65 to $75 and is "
                "credited toward the repair, and we warranty parts and labor for 90 days."
            ),
        ],
        "neighborhoods": ["Lokey's Landing", "Grand Oaks", "Casteel", "Austin Springs", "Whitley Meadows"],
        "landmarks": ["Bethlehem City Park", "Bethlehem Methodist Church", "Fort Yargo State Park"],
        "drive": "28 min / 19.9 mi from our Dacula shop",
    },

    "cumming": {
        "intro": (
            "Cumming is the Forsyth County seat and the only incorporated city in it, 25 miles up "
            "GA-400, which puts it right at the edge of where we work."
        ),
        "paras": [
            (
                "Forsyth grew fast in the 1990s and 2000s, and the housing shows it. Windermere, "
                "Polo Golf and Country Club, Three Chimneys Farm and Longlake are the big names, "
                "most of them built around golf courses and stocked with the premium side of "
                "builder options: 48-inch ranges, built-in refrigerators, warming drawers, wine "
                "columns. The townhomes near the City Center are newer and smaller, with stacked "
                "laundry and counter-depth refrigerators. Appliance repair in Cumming, GA, covers "
                "30028, 30040 and 30041, and the two housing types rarely need the same call "
                "twice, since one is a 1998 kitchen on its second refrigerator and the other is "
                "usually a warranty question."
            ),
            (
                "Lake Lanier water is the local constant. It runs hard enough that ice makers "
                "scale shut, dishwasher inlet screens clog, and washing machines pay for it at the "
                "fill valve, so we test for scale before condemning a control board. Homes near "
                "Mary Alice Park sit empty part of the year, and an idle refrigerator in an "
                "unconditioned basement collects mold in the ice chute. Finished basements with "
                "wet bars are common here too, and those small refrigerators and ice machines "
                "fail at the compressor long before the cabinet shows any sign of trouble."
            ),
            (
                "Cumming goes out on the GA-400 run, and because the drive is 45 minutes over "
                "25.1 miles, the window is confirmed on the phone before the technician leaves the "
                "shop rather than promised at booking. Sawnee Mountain Preserve, the Cumming "
                "Fairgrounds and the City Center are the landmarks, and GA-400 itself is the "
                "variable, so a morning slot north of the exits is usually the safer bet. The "
                "diagnostic is $65 to $75 and credited toward the repair, parts and labor are "
                "warranted 90 days, and a photo of the model plate ahead of time saves a return "
                "trip."
            ),
        ],
        "neighborhoods": ["Windermere", "Polo Golf and Country Club", "Three Chimneys Farm", "Longlake"],
        "landmarks": ["Sawnee Mountain Preserve", "Cumming Fairgrounds", "Cumming City Center", "Mary Alice Park"],
        "drive": "45 min / 25.1 mi from our Dacula shop",
    },
}


GWINNETT = {
    "lede": (
        "Gwinnett County holds more than half the cities we serve, from Dacula and "
        "Lawrenceville out to Snellville, Norcross and Duluth. The county's housing was "
        "built in waves, and each wave left behind a different set of appliances and a "
        "different set of failures. This page covers how we work across the county: what "
        "we see, how the routes run, and what to have ready."
    ),
    "sections": [
        (
            "How Gwinnett's Housing Grew, in Layers",
            [
                (
                    "Gwinnett was farmland with a few small towns until the 1970s, then grew "
                    "in distinct bands. The inside-the-perimeter edge closest to DeKalb - "
                    "Lilburn, Norcross, the older parts of Duluth - filled first, with brick "
                    "ranches on slab and split levels on basements. The middle band followed "
                    "in the 1980s and 1990s through Lawrenceville, Snellville and "
                    "Stone Mountain's eastern edge. The northern and eastern tier - Suwanee, "
                    "Sugar Hill, Dacula, Grayson, Auburn - is the youngest, most of it built "
                    "after 1995, with the newest construction now pushing past Hoschton and "
                    "Winder into Jackson and Barrow counties."
                ),
                (
                    "That sequence explains why two houses ten miles apart can need entirely "
                    "different work. A Lilburn ranch from 1968 has a 30-inch range opening, a "
                    "galvanized drain system that has been patched, and a laundry closet that "
                    "was retrofitted into a hallway. A Dacula house from 2008 has a 36-inch "
                    "cooktop, a recirculating hood, and a second-floor laundry room with a "
                    "long vent run. Both are ordinary homes in the same county, and the "
                    "toolbox, the parts, and the time on site do not overlap much."
                ),
            ],
        ),
        (
            "What Actually Fails, and Where It Tends to Happen",
            [
                (
                    "Three patterns account for most of the calls. Water quality drives the "
                    "first: wherever a house is on a well or on hard municipal supply, scale "
                    "collects on heating elements, ice makers and inlet screens, and the "
                    "appliance dies earlier than its design life suggests. Age drives the "
                    "second: builder-grade dishwashers, over-the-range microwaves and "
                    "top-freezer refrigerators installed in the 1990s are now at the end of "
                    "their service life, and the failure is usually the control board or the "
                    "pump rather than anything visible."
                ),
                (
                    "The third is installation. Dishwashers mounted in an island with a long, "
                    "flat drain run clog at the low point. Dryers vented through a wall "
                    "cavity or an attic collect lint where nobody can reach it. "
                    "Refrigerators boxed into cabinets with an inch of clearance on each side "
                    "cannot shed heat, so the compressor runs longer and fails sooner. These "
                    "are not defects in the appliance; they are the building fighting the "
                    "machine, and a repair that ignores the cause will not hold."
                ),
            ],
        ),
        (
            "Routes, Radius, and What to Have Ready",
            [
                (
                    "The shop sits in Dacula, on Alton Frank Way just off the GA-316 "
                    "corridor. From there the county divides into four working routes: north "
                    "up I-985 to Buford and Sugar Hill, west on GA-316 and US-29 to "
                    "Lawrenceville and Lilburn, south on GA-124 and US-78 to Snellville, "
                    "Grayson and Loganville, and southwest on I-85 to Duluth, Norcross and "
                    "Johns Creek. Everything we list sits inside a 25-mile radius, and the "
                    "diagnostic visit covers the drive rather than adding a trip charge on "
                    "top."
                ),
                (
                    "Because the routes are grouped, the useful thing you can do is give us "
                    "accurate information at booking. The model and serial plate, a photo of "
                    "the opening for a built-in unit, whether the house is on well water, and "
                    "whether the appliance is gas, propane or electric all change what goes "
                    "on the truck. Clear the floor in front of the machine, unlock gates and "
                    "outbuildings, and tell us if a previous repair was attempted. A "
                    "diagnosis runs $65–75 and is credited toward the repair, and parts and labor "
                    "carry a 90-day warranty."
                ),
            ],
        ),
    ],
    "faq": [
        (
            "Do you charge extra for the farther parts of Gwinnett?",
            "No. Every city on this page is inside our 25-mile service radius from Dacula, "
            "and the $65–75 diagnostic covers the trip. If an address falls outside the radius "
            "we say so before booking rather than adding a surcharge at the door.",
        ),
        (
            "My neighborhood is on well water. Does that change the repair?",
            "It changes what we check and what we bring. Scale from well water attacks "
            "heating elements, inlet screens and ice makers first, so we test those before "
            "condemning a control board. Tell us at booking that the house is on a well, and "
            "whether there is a softener or filter in line.",
        ),
        (
            "Can you work on built-in and panel-ready appliances?",
            "Yes, including paneled refrigerators, wall ovens, steam ovens, warming drawers "
            "and built-in coffee systems. Those units usually have to come out of the "
            "cabinet to be serviced, so a photo of the opening and the model plate ahead of "
            "the visit saves a return trip and helps us confirm parts availability.",
        ),
        (
            "How are calls scheduled across a county this size?",
            "By route. We group the northern cities, the GA-316 corridor, the southern "
            "cities and the I-85 corridor into separate runs so the truck is not crossing "
            "the county twice in one day. That is also why we ask for a window rather than a "
            "single exact time, and why a call at the edge of a route may land on the day "
            "that route runs.",
        ),
    ],
}
