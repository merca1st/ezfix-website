"""Researched brand copy for the twelve brand pages added in the 2026 expansion.

Each entry is written from that brand's own failure pattern: which parts fail
first, which come through a dealer channel, and what a technician actually
tests. Nothing here claims factory authorization, certification or warranty
beyond the site's $65–75 diagnostic (credited to the repair) and the 90-day
parts and labor warranty.

Error codes were checked against manufacturer support pages or a parts
supplier's published fault-code list. Brands without a documented residential
code list carry an empty ``codes`` list on purpose.
"""

BRAND_CONTENT = {
    "amana": {
        "tagline": (
            "Top-freezer refrigerators and simple laundry pairs that quit at the "
            "defrost system or the lid lock."
        ),
        "intro": (
            "Amana is the budget line inside Whirlpool Corporation, and most of what we see "
            "are 18-cubic-foot top-freezer refrigerators and basic top-load washers. The "
            "machines are simple, the parts are shared with Whirlpool and Roper, and that "
            "keeps repairs cheap. The failures are predictable: frost builds up in the "
            "freezer, the fridge side warms, or the washer stops with a lid-lock code."
        ),
        "issues": [
            "Freezer cold, refrigerator section warm",
            "Frost or ice on the back wall of the freezer",
            "Washer stops before the spin with a lid code",
            "Washer will not drain, water left in the drum",
            "Dryer runs but produces no heat",
            "Oven or cooktop element dead",
        ],
        "paras": [
            (
                "Amana refrigerators fail at the defrost system more than anywhere else. A "
                "failed defrost heater, a bad terminator or a control that stops running the "
                "cycle lets frost close over the evaporator coil, and the freezer stays cold "
                "while the refrigerator section climbs into the fifties. Homeowners usually "
                "notice soft ice cream first, then milk going off. A technician should pull "
                "the evaporator cover, look at the frost pattern, and ohm the heater and "
                "terminator before condemning the board. A clear pattern across the whole "
                "coil points to a sealed-system problem instead, which changes the conversation."
            ),
            (
                "On the laundry side, Amana top-loaders use the same lid lock and shifter "
                "assembly as the Whirlpool platforms built beside them. The washer stops "
                "mid-cycle, flashes a code, and refuses to spin. Lid locks fail from heat and "
                "lint, and the shifter strips teeth when a heavy load spins off balance. Both "
                "parts are inexpensive and usually on the van. Dryers are simpler still: a "
                "thermal fuse opens when the vent is restricted, and the heater stops. We check "
                "airflow before replacing the fuse, because a new fuse in a clogged vent will "
                "fail again."
            ),
            (
                "Parts are the reason these machines are worth fixing. Whirlpool built "
                "millions of Amana units on shared platforms, so compressors, fan motors, "
                "heaters, valves and boards are stocked locally or available next day. "
                "Dealer-only items are rare, mostly trim and special-order control boards. "
                "Before the visit, write down the model and serial from the refrigerator door "
                "frame or the washer lid and describe what the display shows. If the unit is "
                "past fifteen years and the sealed system is flat, we will say so rather than "
                "sell a repair that will not last."
            ),
        ],
        "codes": [
            ["F21", "front-load washer stopped with water standing: drain hose kinked or pump clogged"],
            ["LdL", "top-load lid did not lock: check for an item under the lid or buildup at the latch"],
            ["F8E1", "washer taking too long to fill: check that both supply valves are open"],
        ],
        "faq": [
            (
                "Is an older Amana refrigerator worth a sealed-system repair?",
                "Usually not past twelve to fifteen years. A compressor or evaporator job runs "
                "close to the price of a new top-freezer, and the cabinet insulation and door "
                "seals are near the end of their life. We quote the repair, then tell you what "
                "a comparable new unit costs.",
            ),
            (
                "Can you still get parts for a discontinued Amana model?",
                "Most mechanical parts, yes. Whirlpool's shared platform means fan motors, "
                "heaters, valves and lid locks stay available long after a model is "
                "discontinued. Control boards and trim are the exceptions, and we check "
                "availability before you approve the work.",
            ),
        ],
    },
    "maytag": {
        "tagline": (
            "Commercial-style top-load washers that fail at the shifter, the suspension rods "
            "and the drain pump."
        ),
        "intro": (
            "Maytag's reputation was built on the commercial-style top-load washer, and that "
            "is still the machine we are called to most. Bravos and MVWC models share their "
            "core parts with Whirlpool, so repairs are practical. The weak points are the "
            "shifter, the suspension rods and the lid lock, plus a dryer line that runs for "
            "decades and then trips a thermal fuse."
        ),
        "issues": [
            "Washer fills and agitates but will not spin",
            "Washer walks across the floor on spin",
            "Lid will not lock, cycle will not start",
            "Water left in the drum after the cycle",
            "Dryer runs with no heat",
            "Refrigerator warm, freezer still freezing",
        ],
        "paras": [
            (
                "The Bravos platform is where most Maytag laundry calls start. The washer "
                "fills, agitates weakly, then stops before the spin with a code on the display. "
                "Most of the time the shifter has failed or the rotor position sensor has "
                "lost its reading, and the control no longer knows where the basket is. "
                "Suspension rods sag with age, so an unbalanced load walks the machine across "
                "the floor. A technician should run the diagnostic cycle, read the stored codes "
                "and check the rods and springs before replacing the shifter, because the two "
                "failures feel identical from the laundry room."
            ),
            (
                "Maytag dryers are famously long-lived, which is why we see twenty-year-old "
                "units still in service. The common failure is no heat: a clogged vent "
                "overheats the cabinet, the thermal fuse opens and the element stops. The fix "
                "is the fuse plus a real vent cleaning, not the fuse alone. Igniters and "
                "cycling thermostats come next, and gas valve coils fail on older machines "
                "after years of heat. Refrigerator calls are usually the evaporator fan or the "
                "defrost system, the same parts used across the Whirlpool family. We also look "
                "at the blower wheel, because lint packed on the fins cuts airflow even when the "
                "vent is clear."
            ),
            (
                "Parts availability is good. Shifter assemblies, suspension rods, lid locks, "
                "thermal fuses, elements and fan motors are stocked locally or arrive within a "
                "day, and aftermarket equivalents are common enough that the estimate should "
                "say which one you are getting. Dealer-only parts are mostly control boards and "
                "specialty trim. Have the model number from the lid or door frame and a "
                "description of the cycle where it stops. If the washer is older and the "
                "transmission or bearing is noisy, we will price that against a new pair rather "
                "than patch it twice."
            ),
        ],
        "codes": [
            ["drn", "top-load washer is not draining properly: often a kinked or clogged drain hose"],
            ["F8E1", "washer taking too long to fill: hot and cold supply not fully open"],
            ["LdL", "lid is not locking: item under the lid or detergent buildup on the lock"],
        ],
        "faq": [
            (
                "Do Maytag Bravos washers have a known shifter problem?",
                "Yes. The shifter and rotor position sensor are the most common failure on the "
                "Bravos and MVWC platform. The symptom is a washer that fills and agitates but "
                "will not spin, often with an F51-type code. Both parts are available and the "
                "repair is straightforward.",
            ),
            (
                "Is a twenty-year-old Maytag dryer worth repairing?",
                "Often, yes. Dryers are simple machines, and a thermal fuse, igniter or belt "
                "costs far less than a new unit. We check the drum bearing and the venting at "
                "the same time, because a worn bearing or a clogged vent will shorten the life "
                "of the new parts.",
            ),
        ],
    },
    "jennair": {
        "tagline": (
            "Downdraft cooktops and pro-style ranges that lose the blower, the igniter or an "
            "oven relay."
        ),
        "intro": (
            "JennAir is Whirlpool's design-led line, and the calls split between downdraft "
            "cooking and the built-in refrigeration that goes with a high-end kitchen. "
            "Downdraft blowers seize, spark igniters quit and oven relays stick. Obsidian and "
            "column refrigerators add sealed-system work. Parts are shared with Whirlpool "
            "where it counts, but glass, trim and control panels are special order. Wall "
            "ovens and warming drawers round out the cooking side."
        ),
        "issues": [
            "Downdraft vent weak or not pulling smoke",
            "Burner clicks without lighting",
            "Oven cold, hot or stuck on after a cycle",
            "Oven door will not unlock after self-clean",
            "Column refrigerator zone running warm",
            "Ice maker not filling or leaking",
        ],
        "paras": [
            (
                "Downdraft cooktops and ranges are the signature JennAir product, and the "
                "blower is the part that fails. The vent motor sits under the chassis, pulls "
                "grease and lint through the housing, and eventually seizes or slows to a hum. "
                "Homeowners notice smoke hanging over the cooktop long before the motor stops. "
                "A technician should remove the cartridge or lift the unit, check the blower "
                "wheel for grease load, test the motor and inspect the duct run for crushed "
                "flex pipe. Replacing the motor without clearing the duct usually brings the "
                "call back within a year."
            ),
            (
                "On the cooking side, the spark module and igniters take the abuse. A burner "
                "that clicks without lighting, or lights and then drops out when the knob is "
                "released, points to a dirty igniter, a cracked ceramic or a weak spark module. "
                "Pro-style ovens use relays on the control board to switch bake and broil "
                "elements, and those relays stick closed or open after years of heat. We check "
                "element resistance, relay output and oven temperature against the set point. "
                "Self-clean cycles are hard on door locks and hinges, so we look at those too."
            ),
            (
                "Refrigeration is the expensive end. JennAir columns and Obsidian built-ins use "
                "a sealed system with a variable-speed compressor, and a warm compartment can "
                "mean a failed evaporator fan, a stuck damper or a refrigerant leak. Those parts "
                "come through Whirlpool's dealer channel, so lead times run several days and "
                "panels have to be handled carefully to avoid scratches. Have the model and "
                "serial from inside the refrigerator or under the cooktop, and clear access to "
                "the unit. Built-in removal takes two people and, on panel-ready models, a plan "
                "for the cabinet fronts."
            ),
        ],
        "codes": [],
        "faq": [
            (
                "Can a JennAir downdraft cooktop be repaired without pulling the counter?",
                "Usually the cartridge or the blower assembly comes out from above, so the "
                "counter stays intact. Ranges need to slide forward. We confirm the model and "
                "the duct layout before the visit so the right motor and gasket come with us.",
            ),
            (
                "Is a JennAir column refrigerator repair worth it?",
                "Usually yes, because the cabinet and panels cost far more than the repair. "
                "Sealed-system work is the exception: a leak on a ten-year-old column deserves "
                "a careful estimate against replacement, and we give you both numbers before "
                "any work starts.",
            ),
        ],
    },
    "hotpoint": {
        "tagline": (
            "Budget GE-built top-freezer refrigerators and laundry that fail at the defrost "
            "heater and the lid switch."
        ),
        "intro": (
            "Hotpoint is GE Appliances' value brand, built on the same platforms as entry-level "
            "GE refrigerators, ranges and laundry. The machines are simple and the parts are "
            "cheap. Most calls are a refrigerator that ices up, an oven element that stops "
            "heating, or a washer that will not drain. Because the design is basic, the "
            "diagnosis is usually quick, and parts are cheap enough that most repairs still "
            "make sense."
        ),
        "issues": [
            "Refrigerator warm, ice on the freezer back wall",
            "Freezer works, fridge never gets cold",
            "Oven will not heat, bake element dead",
            "Burner element stays on full or never heats",
            "Washer will not drain or spin",
            "Dryer takes two cycles to dry",
        ],
        "paras": [
            (
                "Hotpoint refrigerators are top-freezer and mostly frost-free, so the defrost "
                "system does the work. A burned-out defrost heater, a failed bi-metal terminator "
                "or a timer that stops advancing leaves the evaporator iced over, and the "
                "refrigerator section warms while the freezer still holds. The tell is a block "
                "of ice behind the rear panel and a fan hitting frost. We melt the ice, test the "
                "heater and terminator, and check the drain tube, because a plugged drain turns "
                "the same failure into water on the floor. Most of these units are simple enough "
                "that the repair is done in one visit."
            ),
            (
                "Cooking calls are straightforward. Bake elements open, infinite switches stop "
                "cycling, and oven thermostats drift. On gas ranges the spark igniter or the "
                "safety valve is usually the culprit. Laundry follows the same pattern: a lid "
                "switch that no longer closes, a drain pump with a sock or a hair tie in the "
                "impeller, inlet valve screens clogged with sediment. These are inexpensive "
                "parts, and the diagnosis is mostly a matter of testing continuity and watching "
                "the machine run through a full cycle with a load in it. Gas work gets a leak "
                "check at the connections before we leave."
            ),
            (
                "Parts are the strong point. Hotpoint shares GE's component set, so elements, "
                "switches, valves, pumps and fan motors are stocked locally or sold as "
                "low-cost aftermarket parts. Dealer-only items are rare, mostly control boards "
                "on newer models. Before the visit, note the model and serial and whether the "
                "appliance is gas or electric. On a unit over fifteen years old, we price the "
                "repair against a new one honestly, because a repair that costs most of a new "
                "refrigerator rarely makes sense. We also tell you when a part "
                "is no longer made, which happens on older models."
            ),
        ],
        "codes": [],
        "faq": [
            (
                "Are Hotpoint parts hard to find?",
                "No. Hotpoint uses GE's component set, so elements, switches, valves, pumps and "
                "fan motors are stocked locally or sold as low-cost aftermarket parts. Control "
                "boards on newer models are the exception and may take a few days.",
            ),
            (
                "Is a fifteen-year-old Hotpoint refrigerator worth fixing?",
                "Usually not for a sealed-system failure. A compressor or evaporator repair can "
                "approach the price of a new top-freezer. For a heater, fan, thermostat or "
                "defrost part, the repair is inexpensive and worth doing.",
            ),
        ],
    },
    "frigidaire": {
        "tagline": (
            "Gallery and Professional ranges plus Affinity laundry, where control boards and "
            "door locks repeat."
        ),
        "intro": (
            "Frigidaire is the volume brand inside Electrolux, and the parts supply shows it. "
            "Gallery and Professional ranges, Affinity front-load washers, dryers and "
            "dishwashers are all common here, and most wear parts are stocked locally. The "
            "recurring failures are oven control boards, induction power boards, washer door "
            "locks and dishwasher drain pumps. Gallery wall ovens and induction cooktops show "
            "up in the newer kitchens."
        ),
        "issues": [
            "Oven runs cold or will not heat at all",
            "Induction zone dead or tripping the breaker",
            "Washer door will not unlock",
            "Washer will not drain, clothes soaking",
            "Dishwasher standing water, i20 on the display",
            "Refrigerator defrost failure or ice maker fault",
        ],
        "paras": [
            (
                "Frigidaire ranges are where the brand gets expensive. Gallery and "
                "Professional models use an electronic control that runs the oven, and a failed "
                "relay or a bad temperature sensor takes the bake element offline. The oven may "
                "run cold, run hot, or throw a code and refuse to start. Induction models add a "
                "power board that fails after a surge or a spill. A technician should check "
                "element resistance, sensor resistance at room temperature and the control's "
                "output before replacing the board, because the sensor is often the "
                "real fault, and it costs a fraction of the board."
            ),
            (
                "Front-load laundry is the other big category. Affinity washers lock the door "
                "with a wax motor latch that fails, and the machine stops with water inside. "
                "Drain pumps clog with lint and small items, and the boot seal grows mold or "
                "tears at the fold. Bearings fail on older drums and make a rumble on spin. We "
                "test the lock, clear the pump trap, and check the boot and spider before "
                "quoting. Dryers are simpler: element, thermal fuse, moisture sensor, and a vent "
                "that has to be clear for any of them to last."
            ),
            (
                "Dishwashers round out the list, with the i20 and i40 codes covering most of "
                "what we see. A unit that will not drain usually has a clogged filter, a kinked "
                "hose or a failing drain pump, and the code points at the symptom rather than "
                "the part. Frigidaire parts are widely stocked because the brand sells in "
                "volume, so pumps, locks, elements, sensors and boards are usually a day away at "
                "most. Have the model number and the code ready. On a dishwasher past twelve "
                "years, a pump and board together can approach replacement cost."
            ),
        ],
        "codes": [
            ["i20", "dishwasher did not drain completely: check drain hose, air gap and sump"],
            ["i40", "clogged filter or sump: clean the glass trap and filter"],
        ],
        "faq": [
            (
                "What does the i20 code on a Frigidaire dishwasher mean?",
                "The unit did not drain completely. Check the drain hose for kinks, the air gap "
                "and the sump for debris, and the drain pump. Frigidaire's own guidance puts "
                "those ahead of the pump, and they are the cheaper fixes.",
            ),
            (
                "Do Frigidaire induction ranges need special parts?",
                "Yes, the power board is model-specific and not stocked locally. We verify the "
                "board number from the model plate before ordering, and the part usually takes "
                "several days. Element and sensor failures are separate and much cheaper to fix.",
            ),
        ],
    },
    "haier": {
        "tagline": (
            "Compact and apartment-size refrigerators where the thermostat, the start relay and "
            "sealed system decide the call."
        ),
        "intro": (
            "Haier covers the small end of the market: 24-inch refrigerators, apartment units, "
            "wine coolers and combination washer-dryers. Haier bought GE Appliances in 2016, so the "
            "two brands share parts channels and documentation. Most calls are a small "
            "refrigerator that stops cooling, ices up or runs constantly, and the economics are "
            "different from a full-size kitchen unit. Parts are thinner than the big brands, "
            "which shapes the advice."
        ),
        "issues": [
            "Compact refrigerator not cooling at all",
            "Small fridge runs constantly and ices up",
            "Freezer compartment cold, fridge section warm",
            "Wine cooler temperature drifting",
            "Combo washer-dryer will not drain",
            "Clothes still wet after the dry cycle",
        ],
        "paras": [
            (
                "Compact refrigerators are simple, and the failures follow the simplicity. A "
                "thermostat or thermistor drifts, the compressor never gets the signal to cycle, "
                "and the unit runs until the interior ices or the motor overheats. The PTC start "
                "relay on the compressor is another common failure, and it is a cheap part that "
                "mimics a dead compressor. A technician should test the relay, the overload and "
                "the compressor windings before quoting a sealed system, because a cheap "
                "relay and a failed compressor look the same to a homeowner. That "
                "test takes ten minutes and prevents a wrong diagnosis."
            ),
            (
                "The larger Haier units, including the top-freezer and bottom-freezer models "
                "sold alongside GE's entry lines, add a defrost system and an evaporator fan. "
                "Frost on the coil, warm temperatures and a fan that runs without moving cold air "
                "point at the defrost heater or terminator. Control boards on newer units are "
                "the GE-era design and can fail after a power event. Combination washer-dryers "
                "add a drain pump, a door lock and a condenser that clogs with lint, which shows "
                "up as clothes that never dry. We check the lint path and the blower before "
                "condemning the heater."
            ),
            (
                "Parts are the honest limitation. Common mechanical parts, relays, thermostats, "
                "fan motors, door gaskets and drain pumps, are available, but they are not "
                "always on a local shelf. Boards and specialty components usually come from "
                "Haier's parts channel and take a few days. Have the model and serial from "
                "inside the refrigerator or behind the lower kick plate, and clear the unit so "
                "the back is accessible. On a compact unit older than about eight years with a "
                "failed compressor, replacement is usually the better answer. Small units are "
                "also awkward to work on, so labor can outrun the part."
            ),
        ],
        "codes": [
            ["Err1", "combination washer-dryer door not closed: check the latch and door switch"],
            ["Err2", "combination washer-dryer not draining: check the drain pump filter"],
        ],
        "faq": [
            (
                "Is a Haier compact refrigerator worth repairing?",
                "Depends on the fault. A thermostat, relay, fan motor or door gasket is cheap "
                "and worth doing. A failed compressor on a unit over eight years old usually is "
                "not, because the sealed-system repair costs more than a new compact.",
            ),
            (
                "Where do Haier parts come from?",
                "Haier sits inside GE Appliances, so some parts cross over with GE's entry "
                "lines. Common relays, thermostats, fans and pumps are available, but boards and "
                "specialty parts come through Haier's parts channel and take a few days.",
            ),
        ],
    },
    "electrolux": {
        "tagline": (
            "Front-load washers and induction ranges that fail at door locks, drain pumps and "
            "power boards."
        ),
        "intro": (
            "Electrolux builds the front-load laundry and ranges sold under its own name, on "
            "the same platform as Frigidaire. Door locks, drain pumps, door boots and control "
            "boards are the repeat failures. Induction and gas ranges add their own electrical "
            "and ignition problems. Parts are shared with Frigidaire, which keeps most repairs "
            "practical and the parts local. Dryers and dishwashers from the same platform come "
            "through the shop too."
        ),
        "issues": [
            "Washer door will not open after a cycle",
            "Washer stops with water in the drum",
            "Washer shakes or rumbles on spin",
            "Dryer runs but clothes stay damp",
            "Induction zone dead or flashing a code",
            "Oven will not heat or heats unevenly",
        ],
        "paras": [
            (
                "Electrolux front-load washers fail at the door before they fail at the motor. "
                "The wax-motor lock clicks but does not latch, or latches and will not release, "
                "and the cycle stops with water in the drum. Drain pumps clog with lint, coins "
                "and collar stays, and the machine throws a long-fill or long-drain code. The "
                "rubber boot collects water and detergent at the bottom fold and eventually "
                "tears or grows mildew. A technician should test the lock, clear the pump trap, "
                "check the pressure hose and inspect the boot before quoting."
            ),
            (
                "Dryers are usually a heating problem. The element opens, the thermal fuse "
                "blows because the vent is restricted, or the moisture sensor film gets coated "
                "and the cycle ends early with damp clothes. Gas models add igniter and valve "
                "coil failures. We check airflow and vent length first, because a dryer that "
                "cannot move air will keep eating fuses. On the range side, induction models use "
                "a power board that fails after a voltage spike or a boil-over, and the fix is a "
                "board, not a burner. A dryer that trips the breaker gets the element and wiring "
                "checked first."
            ),
            (
                "The parts picture is good because Electrolux and Frigidaire share so much. "
                "Door locks, pumps, boots, elements, sensors and many boards are stocked locally "
                "or arrive next day. Dealer-only parts are usually the induction power boards "
                "and some control panels, which can take a week. Have the model number from the "
                "door frame and the exact code on the display. If the washer needs a drum "
                "bearing or a spider on a machine past ten years, we price the whole job, including labor, "
                "against a new pair before you decide."
            ),
        ],
        "codes": [
            ["E11", "front-load washer long fill time: check inlet hoses and both water valves"],
            ["E21", "washer taking too long to pump out: check the drain hose and pump filter"],
        ],
        "faq": [
            (
                "What do E11 and E21 mean on an Electrolux washer?",
                "E11 is a long fill, meaning the machine is not getting water fast enough. E21 "
                "is a long pump out, meaning it is not draining fast enough. Both usually trace "
                "to hoses, valves or a clogged pump filter rather than the control.",
            ),
            (
                "Is an Electrolux front-load washer worth repairing?",
                "Usually, if the drum and bearing are sound. Door locks, pumps, boots and boards "
                "are all replaceable, and parts are shared with Frigidaire. Once the bearing or "
                "spider fails on an older drum, the repair approaches a new machine.",
            ),
        ],
    },
    "speed-queen": {
        "tagline": (
            "Commercial-grade top loaders that wear out at the transmission, the drain pump and "
            "the water valve."
        ),
        "intro": (
            "Speed Queen builds laundry the way commercial laundromats need it: metal where "
            "other brands use plastic, mechanical controls on many models, and a transmission "
            "instead of a belt-driven wash plate. That makes them repairable for decades. The "
            "calls are still the same wear items, drain pumps, water valves, lid switches and, "
            "on older machines, the transmission itself. Commercial laundromat machines and "
            "home units share most of the same parts."
        ),
        "issues": [
            "Washer will not drain or spin out",
            "Washer fills forever or overflows",
            "Oil under the washer, grinding on spin",
            "Lid switch not registering, no start",
            "Dryer squeals or drum will not turn",
            "Dryer runs cold, no heat",
        ],
        "paras": [
            (
                "The classic Speed Queen top loader is a mechanical machine with a timer, a "
                "pressure switch and a transmission. When it stops draining, the pump has "
                "usually failed or the hose is kinked, and there is no lid-lock interlock to "
                "work through. When it fills forever or overflows, the pressure switch tube is "
                "blocked or the water valve is passing. Transmission failures show up as oil "
                "under the machine, a grinding spin or a tub that will not move. Those are the "
                "calls that decide whether the machine is worth keeping."
            ),
            (
                "Front-load Speed Queen washers use a different set of parts: a door boot, a "
                "drain pump, a drum bearing and a control that stores codes. The boot tears at "
                "the fold and leaks onto the floor, and the bearing rumbles on spin. Dryers are "
                "simple and overbuilt, with a belt, an idler pulley, a thermal fuse and a heating "
                "element, and the idler is the part that squeals first. Commercial-style "
                "controls mean fewer boards to fail, which is why so many of these machines are "
                "still running after fifteen years."
            ),
            (
                "Parts come through Alliance Laundry Systems distributors rather than the "
                "big-box supply chain. Pumps, valves, belts, fuses, elements and lid switches are "
                "available, but transmissions and some drum parts are special order and can take "
                "a week. Have the model and serial from the back panel and the machine's age. "
                "Because these units last, a transmission or bearing repair on a ten-year-old "
                "machine often makes sense, and we will compare the cost against a new Speed "
                "Queen rather than a cheap substitute. Older mechanical models are the easiest "
                "of all, because there is no board to fail."
            ),
        ],
        "codes": [],
        "faq": [
            (
                "Why do Speed Queen washers last longer?",
                "They use metal where other brands use plastic, mechanical controls on many "
                "models and a real transmission. Fewer boards and no lid-lock interlock mean "
                "fewer electronic failures. The wear items, pump, valve and belt, are still "
                "serviceable.",
            ),
            (
                "Can you get Speed Queen parts locally?",
                "Some. Pumps, valves, belts, fuses and elements are available, but transmissions "
                "and drum parts come through Alliance Laundry Systems distributors and may take "
                "a week. We confirm the lead time before you approve the repair.",
            ),
        ],
    },
    "fisher-paykel": {
        "tagline": (
            "DishDrawer dishwashers and SmartDrive top loaders, where the lid latch, flood "
            "switch and controller fail."
        ),
        "intro": (
            "Fisher & Paykel is the New Zealand brand behind DishDrawer dishwashers and the "
            "SmartDrive top-load washer, now owned by Haier. The designs are unusual, and that "
            "changes how they are repaired. Drawer latches, flood switches, drain pumps and "
            "motor controllers are the common failures, and some of those parts come only "
            "through the Fisher & Paykel channel. Refrigerators from the ActiveSmart line turn "
            "up as well."
        ),
        "issues": [
            "DishDrawer fills then stops, water in the base",
            "Drawer will not latch or close flush",
            "Dishes come out gritty after a full cycle",
            "Top-load washer stops mid-cycle or will not spin",
            "Washer overfills or thinks the tub is empty",
            "Refrigerator zone warm, fan running",
        ],
        "paras": [
            (
                "DishDrawer units are two independent dishwashers stacked in one cabinet, and "
                "each drawer has its own pump, controller and flood switch. A drawer that fills "
                "and stops usually has water in the base that tripped the flood switch, or a "
                "drain pump that cannot clear. A drawer that will not latch has a broken lid "
                "actuator or a misaligned runner. Because the drawers share the water supply and "
                "drain, a fault in one can look like a fault in both. We pull the drawer, check "
                "the base for water and test the pump and latch."
            ),
            (
                "SmartDrive top loaders use a direct-drive motor with a controller instead of a "
                "transmission and belt. When the controller fails, the washer stops mid-cycle or "
                "refuses to spin, and the fault code points at the motor or the electronics. The "
                "pressure switch tube clogs and the machine either overfills or thinks it is "
                "empty. Lid locks on later models fail like any other brand. WashSmart models "
                "add a recirculation pump that clogs with lint. We check the tube, the pump "
                "filter and the controller before replacing the stator. The stator itself rarely "
                "fails; the controller is the usual culprit."
            ),
            (
                "Parts availability is the constraint. Fisher & Paykel controllers, stators, "
                "drain pumps and drawer actuators often come only through the brand's parts "
                "channel, so lead times run several days and prices are higher than "
                "Whirlpool-family parts. Some aftermarket pumps and latches exist, and the "
                "estimate will say which one you are getting. Have the model and serial from "
                "inside the drawer or under the lid, and clear space in front of the unit. On a "
                "DishDrawer with a cracked tub or a failed controller in both drawers, the math "
                "can turn against repair."
            ),
        ],
        "codes": [
            ["F30", "DishDrawer flood switch activated: water in the base of the drawer"],
            ["F40", "DishDrawer water flow error: check the inlet supply and drain"],
        ],
        "faq": [
            (
                "Can one DishDrawer be repaired without replacing both?",
                "Yes. Each drawer has its own pump, controller and latch, so a fault in one "
                "usually stays in one. The shared supply and drain are worth checking, because a "
                "blocked drain can affect both drawers at once.",
            ),
            (
                "Are Fisher & Paykel parts hard to get?",
                "Some are. Controllers, stators and drawer actuators often come only through the "
                "Fisher & Paykel channel and take several days. Pumps, latches and hoses are "
                "easier. We price the part and the lead time before booking.",
            ),
        ],
    },
    "wolf": {
        "tagline": (
            "Dual-fuel ranges and wall ovens that lose a burner, an oven relay or a door lock."
        ),
        "intro": (
            "Wolf is part of Sub-Zero Group, and its ranges and ovens are built around heavy gas "
            "burners, infrared griddles and electric ovens in the same chassis. The failures are "
            "mechanical and electrical rather than electronic: igniters, relays, thermostats, "
            "door locks and hinges. Factory parts come through the Sub-Zero Wolf channel, so "
            "lead times matter as much as the diagnosis. Gas and electric work in the same box "
            "complicates the call."
        ),
        "issues": [
            "Burner clicks but will not light",
            "Inner or outer ring will not light",
            "Griddle will not hold temperature",
            "Oven cold, or stuck on after a cycle",
            "Door will not unlock after self-clean",
            "Steam oven not producing steam",
        ],
        "paras": [
            (
                "Dual-stack burners are the heart of a Wolf range, and they are also where "
                "calls start. A burner that lights on the outer ring but not the inner, or clicks "
                "without catching, usually has a dirty or cracked igniter, a misadjusted air "
                "shutter or a weak spark module. The infrared griddle adds a thermostat and an "
                "igniter of its own, and a griddle that will not hold temperature is usually the "
                "thermostat. We check gas pressure at the manifold, clean the burner ports and "
                "test each igniter before replacing the module."
            ),
            (
                "The oven side is electric even on dual-fuel models. Bake and broil elements are "
                "switched by relays on the control board, and those relays stick after years of "
                "heat, which leaves the oven cold, hot or stuck on. Temperature sensors drift, "
                "and the oven runs twenty or thirty degrees off without a code. Self-clean "
                "cycles stress the door lock, and a lock that does not sense within its window "
                "throws an error and shuts the cycle down. We test element resistance, sensor "
                "resistance and relay output, then check the hinge and lock."
            ),
            (
                "Steam ovens and warming drawers add their own parts. A Wolf convection steam "
                "oven needs water, a descaler and a working steam generator, and a unit that "
                "stops producing steam usually has scale in the boiler or a failed pump. Factory "
                "parts for Wolf come through Sub-Zero Group's service channel, not a local "
                "warehouse, so a board or a blower can take several days. Have the model and "
                "serial from the rating plate and clear access to the front. A 48-inch range is "
                "a two-person move, and the gas connection has to be shut off first."
            ),
        ],
        "codes": [
            ["ERR 01", "dual-fuel range self-clean door lock did not sense lock or unlock in 60 seconds"],
        ],
        "faq": [
            (
                "Why does my Wolf oven show a door lock error after self-clean?",
                "The lock motor did not sense the door locked or unlocked within sixty seconds. "
                "Heat and carbon build up on the lock, and the switch stops reading. A reset "
                "sometimes clears it; if the code returns, the lock assembly needs service.",
            ),
            (
                "How long do Wolf parts take?",
                "Factory parts come through Sub-Zero Group's service channel rather than a local "
                "warehouse. Common igniters and sensors move quickly, but boards, blowers and "
                "door parts often take several days. We confirm the lead time before ordering.",
            ),
        ],
    },
    "thermador": {
        "tagline": (
            "Star burners, 60-inch pro ranges and column refrigerators, with ignition and drain "
            "faults leading the calls."
        ),
        "intro": (
            "Thermador sits inside BSH Home Appliances alongside Bosch, which matters for "
            "dishwashers and for parts. The cooking line is built around the Star Burner and "
            "extra-low simmer, and the refrigeration line around built-in columns. Ignition "
            "problems, oven relays, column fan motors and dishwasher drain faults cover most of "
            "what we see. Dishwashers are the volume repair, and cooking is the expensive one."
        ),
        "issues": [
            "Burner clicks continuously or lights late",
            "Simmer will not hold on a low setting",
            "Oven will not heat, or one cavity stays cold",
            "Dishwasher E15 or standing water",
            "Column refrigerator zone warm",
            "Ice maker not filling",
        ],
        "paras": [
            (
                "The Star Burner is a distinctive design with a wide, sealed cap and a low "
                "simmer, and its igniter sits where spills land. A burner that clicks "
                "continuously, lights late or will not hold a simmer usually has a wet or "
                "carboned igniter, a clogged port or a spark module that has weakened. On a "
                "60-inch Pro Grand range there are six burners, a griddle and two ovens, so one "
                "failed igniter can make the whole top feel unreliable. We dry and test each "
                "igniter, clean the ports and check manifold pressure before quoting a module."
            ),
            (
                "The ovens are electric and rely on relays and sensors. A bake element that "
                "never heats, an oven that overshoots or a broil that will not shut off points "
                "at the control board, the sensor or the element. On a large range with two "
                "ovens, the boards are separate and fail separately, so the diagnosis has to "
                "name which cavity. Self-clean door locks and hinges take a beating, and a door "
                "that will not unlock stops the cycle. We check sensor resistance, element "
                "continuity and relay output, then the lock motor."
            ),
            (
                "Refrigeration and dishwashing round out the work. Thermador columns use a "
                "sealed system with a variable-speed compressor, an evaporator fan and a damper, "
                "and a warm zone can be any of the three. Those parts come through BSH's parts "
                "channel and often take several days. Dishwashers share the Bosch platform, so a "
                "drain fault or water in the base is familiar territory, and the codes read the "
                "same way. Have the model and serial, the code on the display and clear access. "
                "Built-in columns and 60-inch ranges need space and, for the range, a shutoff at "
                "the gas valve."
            ),
        ],
        "codes": [
            ["E15", "dishwasher leak protection: water in the base, shut off the water supply"],
            ["E24", "dishwasher drain pump blocked or the pump cover is loose"],
            ["E04", "dishwasher heater electronics fault detected in the self-test"],
            ["E12", "limescale buildup in the dishwasher heat pump: descale the unit"],
        ],
        "faq": [
            (
                "What does E15 mean on a Thermador dishwasher?",
                "The leak protection system found water in the base. Turn off the water supply "
                "and stop using the unit. A technician has to drain the base and find the "
                "source, usually a hose, a sump seal or a pump.",
            ),
            (
                "Are Thermador and Bosch parts the same?",
                "Sometimes. Dishwashers share the BSH platform, so pumps and some components "
                "cross over. Cooking and refrigeration parts are Thermador-specific and come "
                "through BSH's parts channel. We check the model number before ordering.",
            ),
        ],
    },
    "ge-monogram": {
        "tagline": (
            "Built-in columns, Advantium ovens and professional ranges that fail at the sealed "
            "system and the boards."
        ),
        "intro": (
            "Monogram is GE Appliances' built-in line, and the work is different from a "
            "freestanding kitchen. Column refrigerators, professional ranges, Advantium speed "
            "ovens and panel-ready dishwashers dominate the calls. Sealed-system faults, ice "
            "makers, oven relays and magnetrons are the common failures, and trim and panels "
            "come only through GE's dealer channel. The brand shares internals with GE Profile, "
            "which helps with parts."
        ),
        "issues": [
            "Column refrigerator zone warm, freezer fine",
            "Ice maker not filling or leaking",
            "Advantium runs but does not heat",
            "Speed oven halogen mode dead",
            "Pro range burner will not light",
            "Dishwasher not draining",
        ],
        "paras": [
            (
                "Monogram columns are built-in refrigerators with a sealed system, an evaporator "
                "fan and a damper for each zone, and a warm compartment can be any of those or a "
                "refrigerant leak. The units are heavy, panel-ready and surrounded by cabinetry, "
                "so access is half the job. A technician should read the error code, check fan "
                "operation and frost pattern, and test the damper before opening the system. Ice "
                "makers on columns fail at the fill valve and the mold heater, and a leaking "
                "valve shows up as ice under the drawer."
            ),
            (
                "Advantium ovens combine a halogen speed-cook mode with a microwave, and they "
                "fail in both halves. A magnetron that stops heating, a halogen lamp that burns "
                "out or a control board that loses a relay will each leave the oven running "
                "without heat. Professional ranges use spark ignition and electric ovens, so "
                "igniters, spark modules, relays and temperature sensors are the parts that "
                "matter. Panel-ready dishwashers add a pump and a control, and the custom door "
                "has to come off before the unit slides out. Advantium repairs also need the "
                "model and serial, since parts vary by cavity size."
            ),
            (
                "Parts are the practical constraint. Monogram shares internals with GE Profile, "
                "so pumps, fans, igniters, sensors and many boards are available quickly. The "
                "dealer-only items are the ones that hurt: column evaporators, Advantium "
                "magnetrons, custom panels, trim kits and stainless doors, all special order "
                "with lead times measured in days or weeks. Have the model and serial number ready, usually "
                "from inside the refrigerator or behind the oven door, and clear the work area. On a "
                "column past twelve years with a leaking evaporator, we price the repair against "
                "replacement in writing."
            ),
        ],
        "codes": [
            ["dE", "defrost system has not run properly in the last 24 hours"],
            ["CI", "check the icemaker for proper operation"],
        ],
        "faq": [
            (
                "Can a Monogram column be repaired in place?",
                "Usually yes. Most fan, damper, ice maker and control repairs happen with the "
                "unit in the cabinet. Sealed-system work needs the rear accessible and takes "
                "longer. Panel-ready doors come off first, and we plan that into the visit.",
            ),
            (
                "Are Monogram parts dealer-only?",
                "Some are. Pumps, fans, igniters and sensors cross over with GE Profile and move "
                "quickly. Custom panels, trim kits, column evaporators and Advantium magnetrons "
                "come through GE's dealer channel with longer lead times.",
            ),
        ],
    },
    "samsung": {
        "tagline": (
            "French-door refrigerators with ice makers that freeze over, plus laundry "
            "that stops on a code."
        ),
        "intro": (
            "The French-door refrigerator is the Samsung appliance we see most, and the "
            "ice maker inside it is the part we replace most. The ice room sits in the "
            "upper corner or the door, where it stays cold enough to frost over. Add "
            "front-load laundry that throws 4E, 5E and UE, plus ranges on the same "
            "electronics, and you have the shape of the work."
        ),
        "issues": [
            "Ice maker frozen solid, no cubes",
            "Ice room fan humming, ice clumping in the bucket",
            "Water under the crisper drawers",
            "Water dripping inside from the dispenser",
            "Washer stops with 4E, 5E or UE",
            "Oven or cooktop element dead",
        ],
        "paras": [
            (
                "The ice maker is where a Samsung French-door refrigerator usually goes "
                "wrong. Cold air from the ice room keeps the mold at temperature, and a "
                "small fan moves it across the coil. When that fan ices up or the drain "
                "in the ice room clogs, water refreezes around the auger and the bucket "
                "turns into one block. The display may show 22E, 39E or 40E, or nothing "
                "at all. We pull the ice room cover, check the fan for frost and the "
                "drain for ice, then test the heater and thermistor before ordering an "
                "assembly. The maker itself is often sound."
            ),
            (
                "Water on the floor or under the drawers is the second signature. It "
                "comes from three places: the dispenser valve seeping when it should be "
                "shut, the filter housing cracking, or the defrost drain freezing so "
                "meltwater runs into the fridge instead of the pan. Newer models add a "
                "fourth, the autofill pitcher, and the panel shows 76C when it senses "
                "water in that compartment. We dry the area, watch a fill cycle, and "
                "check the drain trough and its heater before replacing a valve that was "
                "never the problem. A drain clip missing from the tube explains a lot of "
                "repeat leaks."
            ),
            (
                "Laundry is the other half of the calls. A front loader that stops with "
                "4E is not getting water, 5E means it will not pump out, and UE means "
                "the load would not balance at spin. Past eight years, UE often traces "
                "to worn suspension or a drum bearing rather than the laundry itself. "
                "Top-load Samsung washers use a rotor and stator instead of a belt, and "
                "a failed stator reads like a control board until you ohm it. Send the "
                "model and serial from the door frame, and note whether the drum turns "
                "freely by hand."
            ),
        ],
        "codes": [
            ["4E", "washer not filling: check that both supply valves are open and the inlet screens are clear"],
            ["5E", "washer not draining: check the drain hose for a kink and the pump filter for debris"],
            ["UE", "unbalanced load: redistribute the laundry, then check the suspension if it repeats"],
            ["22E", "fridge fan error: frost around the fan or a door left open, not always a failed motor"],
        ],
        "faq": [
            (
                "Why does my Samsung ice maker keep freezing into one block?",
                "The ice room is not draining or the fan has stopped moving cold air. "
                "Water drips into the bucket, refreezes, and welds the cubes together. A "
                "heater, fan or drain fix is cheaper than a new ice maker, so we test "
                "those first.",
            ),
            (
                "Does a Samsung compressor failure mean a new refrigerator?",
                "Not always. The sealed system can be repaired, but the cost is high and "
                "the repair has to be done properly with a new drier and a deep vacuum. "
                "On a unit past ten years we price it against replacement in writing.",
            ),
        ],
    },
    "lg": {
        "tagline": (
            "Linear compressors, inverter boards, and a refrigerator that warms while "
            "the freezer holds."
        ),
        "intro": (
            "LG's linear compressor is a piston driven straight by an inverter board, "
            "with no crank or connecting rod. It runs quiet and efficient, and when it "
            "fails the refrigerator warms while the freezer may still hold temperature. "
            "The same inverter electronics sit behind many of the washer faults we see. "
            "Most LG calls come down to reading what the board reports before condemning "
            "a compressor that costs more than the food inside."
        ),
        "issues": [
            "Refrigerator warm, freezer still freezing",
            "Compressor humming or hot, no cooling",
            "Freezer fan code on the display",
            "Washer will not drain, OE on the panel",
            "Washer stops on UE at the spin",
            "Ice maker or dispenser not working",
        ],
        "paras": [
            (
                "A linear compressor moves a piston on a magnetic field, and the "
                "inverter board shapes the current that drives it. When the winding "
                "shorts or the piston wears, the fridge side climbs while the freezer "
                "keeps freezing, and the compressor may be silent, humming, or too hot "
                "to touch. The repair is a compressor and a seal kit: new grommets, a "
                "filter drier, and a long evacuation, because moisture left in the "
                "system kills the replacement. We measure winding resistance and check "
                "for a ground before quoting the job. A compressor that reads good but "
                "will not start points back at the board."
            ),
            (
                "The inverter board lives in a metal box on the back of the "
                "refrigerator, and a small LED flashes a count that tells a technician "
                "what it sees. A board that has failed often takes the compressor with "
                "it, so replacing the board alone is a gamble we try to avoid. Frost "
                "tells the other story: a system low on charge shows a partial pattern "
                "on the coil, while a fan problem leaves a full coil with no air moving "
                "across it. Er FF means the freezer fan has stopped, not the compressor, "
                "and it is the cheaper call by far."
            ),
            (
                "On the laundry side, OE means the washer did not drain, and the answer "
                "is usually a filter full of lint, a kinked hose, or a pump with a coin "
                "jammed in the impeller. UE is a balance fault, and on an older front "
                "loader it can mean the spider has cracked where the drum meets the "
                "shaft. Dispenser and ice maker faults on LG refrigerators usually come "
                "down to a valve or a frozen fill tube. Inverter boards and compressors "
                "are model-specific and rarely stocked locally, so the part number "
                "matters more than the brand."
            ),
        ],
        "codes": [
            ["OE", "washer did not drain: check the drain hose and clean the pump filter"],
            ["UE", "unbalanced load: rearrange the load, then check the suspension and drum bearing"],
            ["Er FF", "freezer fan motor not turning: ice or frost around the fan, or a failed motor"],
        ],
        "faq": [
            (
                "How long does an LG linear compressor repair take?",
                "It is a sealed-system job, so the unit has to be opened, the old "
                "compressor cut out, a new drier installed and the system evacuated. "
                "That is most of a day, and the part is model-specific. We confirm the "
                "compressor number and lead time before scheduling.",
            ),
            (
                "Is OE always a bad drain pump on an LG washer?",
                "No. A kinked hose, a clogged filter or a drain pipe that sits too high "
                "will throw the same code. We check those first because they cost "
                "nothing. If the pump runs and nothing moves, the pump or its impeller "
                "is the next suspect.",
            ),
        ],
    },
    "whirlpool": {
        "tagline": (
            "Cabrio washers, dryers that lose heat, and the refrigerator parts we "
            "already carry on the truck."
        ),
        "intro": (
            "Whirlpool appliances turn up in every price bracket, and the Cabrio "
            "top-loader is the machine we see most. The design uses a shifter and a "
            "rotor position sensor instead of a transmission, and both fail in ways that "
            "look like a control board. Dryers are simple and last decades. "
            "Refrigerators, dishwashers and ranges share parts with a dozen sister "
            "brands, which keeps most repairs to one visit."
        ),
        "issues": [
            "Cabrio fills and agitates but will not spin",
            "Lid will not lock, cycle will not start",
            "Washer leaves water in the drum",
            "Dryer runs but clothes stay cold and damp",
            "Refrigerator warm, freezer still freezing",
            "Dishwasher standing water, float switch stuck",
        ],
        "paras": [
            (
                "A Cabrio that fills and agitates but will not spin is the classic call. "
                "The shifter sits under the basket and moves a splined hub between wash "
                "and spin; when its teeth strip, the basket never engages. The rotor "
                "position sensor reports where the basket is, and a bad one leaves the "
                "control guessing. We run the diagnostic cycle, read the stored fault, "
                "and check the hub and shifter before touching the board. F5E2 means the "
                "lid did not lock, and F9E1 means the drain ran long. Two different "
                "parts, two different fixes, and the code tells you which."
            ),
            (
                "Whirlpool dryers are built on a platform shared with Maytag, Amana and "
                "Roper, and the failures are the same across all of them. No heat "
                "usually means an open thermal fuse, a burned element, or a cycling "
                "thermostat that stopped closing. A fuse that opens is a symptom: lint "
                "or a crushed vent caused it, and the new fuse will open again unless "
                "the duct is cleared. Gas models add igniter and coil failures. We "
                "measure the element, check airflow at the hood, and look at the blower "
                "wheel for lint packed on the fins."
            ),
            (
                "Kitchen calls split three ways. Top-freezer and French-door "
                "refrigerators lose the evaporator fan or the defrost heater, and the "
                "fridge warms while the freezer holds. Dishwashers stop draining when "
                "the pump impeller jams or the float switch sticks, and the float is "
                "often the cheaper of the two. Ranges need an igniter or a thermostat. "
                "Because these parts are shared across the family, drain pumps, lid "
                "locks, shifter assemblies, elements and fuses ride on the truck, and "
                "most of these calls close without a second visit or an extra trip."
            ),
        ],
        "codes": [
            ["F5E2", "top-load lid will not lock: clear debris from the lock and check its harness"],
            ["F9E1", "long drain: the water level did not drop after the pump ran"],
            ["F8E1", "long fill: confirm both supply valves are open and the inlet screens are clear"],
        ],
        "faq": [
            (
                "Why does my Cabrio stop before the spin?",
                "The shifter or the rotor position sensor has probably failed, so the "
                "control cannot tell where the basket is. A worn hub causes the same "
                "symptom. We run the diagnostic and read the stored code before "
                "replacing either part, since they are priced differently.",
            ),
            (
                "Can a Whirlpool dryer be fixed the same day?",
                "Usually. Thermal fuses, elements, thermostats and belts are common "
                "parts we carry. If the vent is restricted we clear it during the visit, "
                "because a dryer that cannot move air will keep failing. Gas valve coils "
                "are also stocked.",
            ),
        ],
    },
    "ge": {
        "tagline": (
            "GE and GE Profile, from the refrigerator motherboard to the oven sensor and "
            "door switch."
        ),
        "intro": (
            "GE appliances sit in a large share of Gwinnett kitchens, and the line runs "
            "from builder-grade to the Profile models. Base units are simple and cheap "
            "to fix. Profile adds variable-speed compressors, dual evaporators and touch "
            "controls, and those parts are model-specific. The work we do most is "
            "refrigerator fan and sealed-system repair, oven sensors and door locks, and "
            "the igniters that fail on any gas range."
        ),
        "issues": [
            "Refrigerator warm, freezer fine, fan noise",
            "Frost on one corner of the evaporator only",
            "Oven will not heat, F3 on the display",
            "Oven door locked after self-clean",
            "Burner clicks without lighting",
            "Washer will not start or drain",
        ],
        "paras": [
            (
                "A GE refrigerator that stops cooling has a frost pattern worth reading. "
                "Pull the evaporator cover in the freezer: an even layer of frost across "
                "the coil means the sealed system is working and the fault is air, a fan "
                "or a damper. Frost in one corner only, or none at all, points to a "
                "charge loss. On Profile models with two evaporators, each compartment "
                "has its own fan and thermistor, so a warm fridge with a cold freezer "
                "can be the fresh-food fan or a stuck damper. The main board sits behind "
                "a panel at the back, where a failing relay shows heat discoloration."
            ),
            (
                "Oven faults on GE ranges are usually one of three parts. F3 means the "
                "temperature sensor failed or its wiring opened, and the sensor is cheap "
                "enough to replace before the control. F9 points at the door lock "
                "circuit after a self-clean cycle, and the lock motor or its switch is "
                "the usual culprit. F2 means the oven ran hotter than it should, which "
                "can be a stuck relay on the board. Gas ranges add spark igniters, and a "
                "burner that clicks without lighting has a wet or cracked one. We test "
                "the sensor cold, then watch the oven through a full preheat."
            ),
            (
                "Laundry and dishwashing round out the list. A GE washer that will not "
                "start often has a lid switch or lid lock that no longer closes, and one "
                "that will not drain has a pump with debris in the impeller. Dishwashers "
                "stop mid-cycle when the float or the drain pump fails. Parts are the "
                "easy part: GE's distribution is broad, so fans, sensors, igniters and "
                "pumps are a day away. Profile boards and dual-evaporator parts are not, "
                "and we check availability before promising a day. Most of these jobs "
                "are an afternoon once the part is on the truck."
            ),
        ],
        "codes": [
            ["F3", "oven sensor failed or its wiring is open: sensor first, then the control"],
            ["F9", "door lock circuit fault: the lock motor or its switch did not read correctly"],
            ["F2", "oven temperature exceeded its limit: often a relay stuck closed on the board"],
        ],
        "faq": [
            (
                "What is different about GE Profile versus base GE?",
                "Profile models carry variable-speed compressors, dual evaporators and "
                "touch controls, and those parts are specific to the model. Base GE "
                "refrigerators and ranges use simpler boards and shared parts. That "
                "changes both the price and how long the repair takes.",
            ),
            (
                "Should I replace the oven sensor or the control board first?",
                "The sensor. It costs a fraction of the board, it fails more often, and "
                "an open sensor throws the same F3. We measure its resistance at room "
                "temperature before ordering anything, then test the board only if the "
                "new sensor does not clear the code.",
            ),
        ],
    },
    "kitchenaid": {
        "tagline": (
            "Dishwashers that lose a pump, ranges that lose an oven, and the door "
            "latches in between."
        ),
        "intro": (
            "KitchenAid is Whirlpool's upmarket cooking and dishwashing line, and the "
            "dishwasher is what most people call us about. The stainless tub and the "
            "wash system are built to last, but the circulation pump, the drain pump and "
            "the door latch are wear items. Ranges and built-in refrigerators share "
            "platforms with Whirlpool, which helps on parts. What separates a good "
            "repair here is using the OEM pump and latch rather than a copy that fits."
        ),
        "issues": [
            "Dishes gritty after a full cycle",
            "Standing water in the tub",
            "Door will not latch or start",
            "Oven will not heat, element cold",
            "Burner clicks without lighting",
            "Ice maker or defrost failure",
        ],
        "paras": [
            (
                "The circulation pump is the heart of a KitchenAid dishwasher, and when "
                "it slows the dishes come out gritty no matter what detergent you use. "
                "The pump and motor are one sealed assembly at the sump, and a worn "
                "impeller or a failing winding shows up as a hum, a code, or a wash arm "
                "that barely turns. F4E4 means the control lost communication with that "
                "pump. The drain pump is separate and smaller, and it jams when glass or "
                "a produce label gets into the impeller. Both pumps sit under the tub, "
                "which comes out with the unit on its back."
            ),
            (
                "The door latch is the other repeated failure. KitchenAid uses a slide "
                "latch with a switch inside, and when the switch stops reading, the "
                "cycle will not start and the display shows F5E1. Some owners force the "
                "door and crack the latch body, which turns a cheap switch into a full "
                "assembly. The control sits behind the front panel and runs the pump, "
                "the heater and the vent. F1E1 means a relay on that board is stuck "
                "closed, and F6E1 means the unit never filled, usually a clogged inlet "
                "screen behind the toe panel."
            ),
            (
                "Because KitchenAid sits inside Whirlpool Corporation, the parts bin is "
                "shared. Drain pumps, heater elements, water valves and many latches "
                "cross over with Whirlpool and Maytag dishwashers, and those are stocked "
                "locally. Control boards and stainless door panels are "
                "KitchenAid-specific and take longer. Ranges use the same oven controls "
                "and igniters as the Whirlpool family, and refrigerators use the same "
                "evaporator fans and defrost parts. On a machine past twelve years, a "
                "pump plus a board deserves a price comparison against a new unit, and "
                "we give you both numbers."
            ),
        ],
        "codes": [
            ["F4E4", "control lost communication with the circulation pump and motor assembly"],
            ["F5E1", "door switch did not close: latch assembly or its harness"],
            ["F1E1", "relay stuck closed on the electronic control board"],
            ["F6E1", "dishwasher will not fill: check the float and the inlet valve screen"],
        ],
        "faq": [
            (
                "Are KitchenAid and Whirlpool dishwasher parts the same?",
                "Many are. Drain pumps, heaters, valves and several latches cross over, "
                "which keeps those repairs quick. The control board, the wash arms and "
                "the stainless panels are KitchenAid-specific. We check the part number "
                "against your model before ordering.",
            ),
            (
                "Why do my dishes come out gritty when the dishwasher runs?",
                "Usually the circulation pump or a clogged filter. If the wash arms turn "
                "weakly and the filter is clean, the pump is worn and the spray pressure "
                "is gone. That is a pump and motor assembly, not a detergent problem.",
            ),
        ],
    },
    "sub-zero": {
        "tagline": (
            "Built-in and column refrigeration where the sealed system and the gasket "
            "decide the job."
        ),
        "intro": (
            "Sub-Zero builds refrigerators to be serviced, not replaced. A 500 Series "
            "built-in or a column can run for twenty-five years, and the cabinet, the "
            "panels and the door hardware are worth more than the parts that fail. The "
            "work is heavier than a standard refrigerator: sealed systems with two "
            "compressors, doors that weigh as much as a person, and cabinets built "
            "around the unit. We take those calls because the alternative is a kitchen "
            "tear-out."
        ),
        "issues": [
            "One compartment warm, the other fine",
            "Compressor running, no cooling",
            "Ice on the evaporator, defrost not finishing",
            "Door gasket not sealing, condensation inside",
            "Ice maker not filling or leaking",
            "Condenser coil packed with dust",
        ],
        "paras": [
            (
                "Getting a Sub-Zero out is half the job. A 48-inch built-in is anchored "
                "to the cabinet through brackets at the top and sides, plumbed to a "
                "water line, and often trimmed with panels fitted to the unit. The "
                "grille comes off first, then the panels, then the brackets. It takes "
                "two people, a low lift and a floor protected with plywood. On a column, "
                "the door and its hinges come off before the unit slides, and the weight "
                "still makes one person a bad idea. We measure the opening and the path "
                "to it before the day of the repair."
            ),
            (
                "The sealed system is where the money goes. A 500 Series uses one "
                "compressor for the refrigerator and another for the freezer, so a "
                "single warm compartment can mean one failed compressor, one bad start "
                "relay or a leak on one circuit. We check the frost pattern, the "
                "condenser for dust, and the pressures before opening anything. A unit "
                "that lost charge gets a leak search, a new drier and a proper "
                "evacuation. Gaskets are the quiet failure: a door that passes the "
                "dollar-bill test in one spot and not another leaks all day."
            ),
            (
                "Columns and wine storage add their own parts. A column runs a "
                "variable-speed compressor with a thermistor in each zone, and a warm "
                "zone is often a damper or a fan rather than the compressor. Wine units "
                "hold tighter temperatures and punish a drifting thermistor. Parts come "
                "through Sub-Zero's dealer channel, so a compressor, a gasket or a "
                "control can take several days, and panel-ready doors have to come off "
                "without damage. Past twenty years with a failed compressor and a soft "
                "gasket, we put both numbers side by side."
            ),
        ],
        "codes": [
        ],
        "faq": [
            (
                "Can a Sub-Zero built-in be repaired without removing it?",
                "Most fan, damper, ice maker and control work happens in place once the "
                "grille and panels are off. Compressor and evaporator work needs the "
                "rear accessible, and a 48-inch unit usually has to come out. We plan "
                "the move before the visit.",
            ),
            (
                "Is an older Sub-Zero worth the repair cost?",
                "Often yes, because the cabinet and panels cost far more than the "
                "repair. A compressor on a unit past twenty years with tired gaskets is "
                "the case where we suggest comparing the repair against a new built-in, "
                "in writing.",
            ),
        ],
    },
    "viking": {
        "tagline": (
            "Pro-style ranges, cooktops and hoods, where ignition and relay failures "
            "lead the call list."
        ),
        "intro": (
            "Viking built its reputation on the open-burner professional range, and "
            "those ranges are still the bulk of what we see. They are heavy, gas on top "
            "and electric in the oven, with spark ignition and a relay board that "
            "switches the elements. The failures are mechanical: igniters that quit "
            "after a boil-over, relays that stick after years of heat, door locks that "
            "will not release. Parts come through Middleby's service channel now, which "
            "shapes what we can promise."
        ),
        "issues": [
            "Burner clicks but will not light",
            "Burner lights then drops out when the knob is released",
            "Oven never heats or heats constantly",
            "Oven runs fifty degrees off the setting",
            "Door will not unlock after self-clean",
            "Hood blower weak or noisy",
        ],
        "paras": [
            (
                "Open burners on a Viking range light from a spark igniter at each "
                "burner, fed by a module that fires them in sequence. A burner that "
                "clicks but will not light usually has a wet or carboned igniter, a cap "
                "that is not seated, or a port blocked by spilled food. A burner that "
                "lights and then drops out when the knob is released points at the flame "
                "sensor or the gas valve. We dry and test each igniter, check the spark "
                "at the tip, and set the air shutter before replacing a module. The "
                "simmer setting gets checked too, since a clogged port ruins it first."
            ),
            (
                "The oven side is electric and runs on relays. Bake and broil elements "
                "are switched by relays on a board behind the control panel, and after "
                "years of heat those relays weld shut or stop closing. The result is an "
                "oven that never heats, heats constantly, or overshoots the setting by "
                "fifty degrees. The thermostat and the temperature sensor are separate "
                "failures. Self-clean cycles stress the door lock motor and its switch, "
                "and a lock that will not release leaves the oven unusable until it is "
                "freed. We test the element, the sensor and the relay output in that "
                "order."
            ),
            (
                "Viking is owned by Middleby, and parts move through that service "
                "network rather than a local warehouse. Igniters, spark modules, "
                "thermostats and relays are usually available; control boards, door lock "
                "assemblies and specialty pieces for older ranges take longer and cost "
                "more. The ranges themselves are the other constraint. A 48-inch or "
                "60-inch unit weighs several hundred pounds, needs a shutoff at the gas "
                "valve, and has to come out for rear service. We plan that into the "
                "visit, including the help needed to move it, and we service the hood "
                "and cooktop on the same trip when the kitchen has them."
            ),
        ],
        "codes": [
        ],
        "faq": [
            (
                "Why does one Viking burner click and never light?",
                "The igniter is wet, cracked or carboned over, or the burner cap is not "
                "seated. A boil-over is the usual cause. If the spark is strong at the "
                "tip and the burner still will not catch, the gas valve or the burner "
                "tube is the next check.",
            ),
            (
                "How long do Viking parts take to arrive?",
                "Common igniters, thermostats and relays move quickly through Middleby's "
                "service network. Control boards, door lock assemblies and parts for "
                "older ranges often take several days. We confirm the part number and "
                "lead time before you approve the work.",
            ),
        ],
    },
    "bosch": {
        "tagline": (
            "Dishwashers first, then heat-pump dryers and laundry, with pumps and seals "
            "doing most of the failing."
        ),
        "intro": (
            "Bosch sells dishwashers in tiers, from Ascenta through the 300, 500 and 800 "
            "Series to Benchmark, and the same basic wash system sits under all of them. "
            "What changes is the quiet package, the rack hardware and the controls. The "
            "dishwasher is the volume repair here, with drain pumps, circulation pumps "
            "and sump seals. Bosch also builds washers, heat-pump dryers, ranges and "
            "induction cooktops, and those bring their own diagnostics."
        ),
        "issues": [
            "Water in the base, E15 on the display",
            "Standing water, E24 or E25",
            "Dishes cloudy, wash arms weak",
            "Dryer runs but clothes stay damp",
            "Washer door will not release",
            "Cooktop zone dead or tripping the breaker",
        ],
        "paras": [
            (
                "Most Bosch dishwasher calls start with water where it should not be. "
                "E15 means the leak sensor in the base has tripped, and the source is "
                "usually the sump seal, a hose clamp or the circulation pump seal. E24 "
                "and E25 mean the unit is not draining, and the first check is the "
                "filter and the drain pump cover, not the pump itself. The circulation "
                "pump is a sealed unit, and when it fails the wash arms lose pressure "
                "and the dishes come out cloudy. We pull the base panel and follow the "
                "trail before quoting anything."
            ),
            (
                "Heat-pump dryers work differently from a vented dryer. They move air in "
                "a closed loop through a condenser and an evaporator, heat it, and pull "
                "the moisture back out, so there is no duct to clean. The trade is that "
                "lint and dust collect in the condenser and the base filter, and a unit "
                "that stops drying is usually restricted rather than broken. We clean "
                "the heat exchanger, check the fan and the compressor, and test the "
                "humidity sensor before quoting a board. Bosch ranges and cooktops add "
                "elements and induction boards."
            ),
            (
                "Bosch washers are front loaders with a door lock, a drain pump and a "
                "drum on a spider, and the failures mirror the European design: locks "
                "that will not release, pumps that clog, bearings that rumble. Their "
                "dishwashers share pumps and seals across the series, which helps, but "
                "the control boards are model-specific and rarely on a local shelf. "
                "Induction cooktops need a power board matched to the zone count. Before "
                "the visit, send the model and serial from the door edge or the tub "
                "frame, and say whether the unit is on a dedicated circuit."
            ),
        ],
        "codes": [
            ["E15", "water in the base: the leak protection system has tripped, shut off the supply"],
            ["E22", "filter blocked with food soil: remove and clean the filter"],
            ["E25", "drain pump blocked or the pump cover is loose"],
        ],
        "faq": [
            (
                "Why does my Bosch dishwasher show E15?",
                "The leak sensor in the base pan has detected water. Turn off the water "
                "supply and stop running it. A technician drains the base and finds the "
                "source, which is usually a sump seal, a hose clamp or the circulation "
                "pump seal.",
            ),
            (
                "Are Bosch dishwasher parts shared across the series?",
                "Pumps, seals and many racks are shared from Ascenta up through "
                "Benchmark, so those repairs are straightforward. Control boards and "
                "display panels are model-specific. We check the number on the rating "
                "plate before ordering.",
            ),
        ],
    },
}
