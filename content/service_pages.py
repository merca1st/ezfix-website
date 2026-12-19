"""Long-form copy for seven appliance service pages.

Each entry covers one appliance category with its own failure pattern:
how the unit is built, where it fails, and what the technician tests.
Copy is limited to the site's real offer: a $65–75 diagnostic credited
toward the repair when approved, and a 90-day parts-and-labor warranty.
"""

SERVICE_CONTENT = {
    "microwave": {
        "blurb": (
            "Countertop, over-the-range and built-in microwaves: no heat, "
            "dead keypads, arcing and blown fuses."
        ),
        "intro": (
            "A microwave that runs but stays cold usually has a failed magnetron, "
            "diode or capacitor in the high-voltage circuit. We service countertop, "
            "over-the-range and built-in models, handling the high-voltage side safely "
            "with the unit discharged and tested before any part is replaced."
        ),
        "symptoms": [
            "Runs but food stays cold",
            "Buzzing or humming, no heat",
            "Keypad dead or buttons unresponsive",
            "Blows the circuit breaker or fuse",
            "Arcing, sparks or burning smell",
            "Turntable not spinning",
            "Door won't latch or starts while open",
            "Display shows dashes or resets",
            "Vent fan or cooktop light dead",
            "Rust or peeling inside the cavity",
        ],
        "paras": [
            (
                "Heating problems in a microwave almost always trace to the high-voltage "
                "side. The transformer steps line voltage up to roughly 2,000 volts, a "
                "capacitor and diode double it, and the magnetron turns that into microwave "
                "energy. The technician discharges the capacitor, then tests the diode, "
                "capacitor, transformer and magnetron rather than replacing parts at "
                "random. A magnetron that is weak but still oscillating produces some "
                "warmth, which is why 'it heats a little' is not a reason to skip the "
                "test. A blown line fuse after a power surge often points to a shorted "
                "diode or capacitor, and replacing the fuse alone simply repeats the "
                "failure. High-voltage work here is done by the technician with the unit "
                "unplugged and discharged."
            ),
            (
                "Door interlock switches are the safety gate on every microwave. Three "
                "microswitches confirm the door is closed and the latch is seated; when "
                "one sticks or fails, the unit either refuses to start or runs with the "
                "door ajar and throws sparks. Arcing inside the cavity usually means a "
                "damaged waveguide cover, burned paint or food residue on the tray "
                "support, though a bent stirrer fan or a failing magnetron can do the "
                "same. Keypads fail from steam and spilled liquid working under the "
                "membrane. On over-the-range models the vent fan and light share a control "
                "board with the keypad, so one shorted trace can kill several functions "
                "at once."
            ),
            (
                "Over-the-range units add their own failure points: the exhaust fan "
                "motor, the charcoal or grease filter, and the damper that opens and "
                "closes with the vent. A weak fan is usually a blocked duct or a seized "
                "motor, not a board. Turntable failures are simple: a worn motor or a "
                "cracked coupler, cheap to fix. We also look at how the unit is "
                "mounted and whether the cabinet outlet is shared with other appliances, "
                "because a microwave on a loaded circuit will trip a breaker under normal "
                "use. Built-in and drawer models get the same bench checks, with trim "
                "removed carefully so the cabinet finish is not damaged. If the cavity is "
                "rusted through or the magnetron and board have both failed, we say "
                "plainly that replacement makes sense."
            ),
        ],
        "faq": [
            (
                "Why does my microwave run but not heat anything?",
                "That points to the high-voltage circuit. A shorted diode, a weak "
                "magnetron or a failed capacitor can all let the fan and light run while "
                "no microwave energy reaches the food. We test the whole circuit before "
                "quoting a part.",
            ),
            (
                "Is it safe to keep using a microwave that sparks?",
                "No. Shut it off and unplug it. Arcing burns the cavity and can damage the "
                "waveguide and magnetron, and it can ignite residue inside. A technician "
                "needs to inspect the waveguide cover, stirrer and high-voltage parts "
                "before it runs again.",
            ),
            (
                "Can you replace the keypad on an over-the-range microwave?",
                "Usually yes. The membrane keypad and control board are separate parts on "
                "most models, and we replace whichever failed. Some older units use a "
                "one-piece control assembly that is no longer stocked, and we check "
                "availability before the visit.",
            ),
            (
                "Why does my microwave trip the breaker every time it starts?",
                "A dead-short diode, capacitor or magnetron draws too much current the "
                "moment the high-voltage circuit energizes. The breaker is doing its job. "
                "Do not keep resetting it; unplug the unit and have the high-voltage "
                "components tested.",
            ),
        ],
    },
    "stove": {
        "blurb": (
            "Gas burners, spark igniters, burner caps, coils and radiant elements: "
            "the stove-top side of a range."
        ),
        "intro": (
            "Most stove-top failures are small and specific: a clogged burner port, a "
            "cracked igniter, a bad spark module or an open heating element. We repair "
            "gas and electric cooktops and the surface of household stoves, checking "
            "flame quality and element current rather than swapping parts until "
            "something works."
        ),
        "symptoms": [
            "Burner clicks but won't light",
            "Igniter clicks nonstop",
            "Flame yellow, lazy or uneven",
            "One burner dead, others fine",
            "Burner won't turn down",
            "Gas smell near a burner",
            "Coil element cold or half-hot",
            "Smooth top cracked or scorched",
            "Spill baked under a burner cap",
            "Knob turns but gas won't flow",
        ],
        "paras": [
            (
                "On a gas stove the burner is a simple piece of metal, and most complaints "
                "come from something sitting where it should not. Boiled-over sugar, "
                "grease and rust block the ports under the cap, so the flame burns "
                "yellow, lifts off the burner or lights on one side only. A cap that is "
                "cracked or sitting crooked gives the same result. We pull each cap, "
                "clean the ports, check the brass orifice and look at the burner base for "
                "corrosion from years of spills. A burner that will not turn down is "
                "usually a valve that needs cleaning or replacement, and that gets the "
                "gas smell complaint too. If we confirm a gas leak, we shut the supply "
                "off and stop there."
            ),
            (
                "Clicking igniters account for a large share of gas stove calls. Each "
                "burner has a ceramic spark electrode, and when one cracks or the wire "
                "grounds out, the spark jumps somewhere other than the gas. The control "
                "module fires all electrodes together on most stoves, so a single shorted "
                "igniter can make every burner click or stop the others from lighting. On "
                "spark-ignited stoves the module is a common wear item, though a damp or "
                "dirty electrode is more often the culprit. We test each electrode and "
                "lead for continuity and insulation, clean the burner rings, and check that "
                "the ignition switch behind the knobs is not stuck closed. A stove that "
                "keeps clicking with the knobs off usually has moisture in the switch or "
                "a grounded igniter."
            ),
            (
                "Electric coil stoves fail at the element, the receptacle or the infinite "
                "switch behind the knob. A coil that glows only partway, or not at all, "
                "can be a burned element or a loose plug; the receptacle often melts with "
                "it and should be replaced at the same time. On smooth-top radiant stoves "
                "the element sits under the glass, and a cold zone may be a failed "
                "element, a bad thermal limiter or an infinite switch. A cracked glass "
                "surface is a safety issue, especially with a radiant element underneath, "
                "and we will not patch it. Spills baked onto the glass trap heat and cause "
                "scorching, so we clean the surface and test each zone with a meter before "
                "replacing anything."
            ),
        ],
        "faq": [
            (
                "My gas burner won't light and I hear clicking. What causes that?",
                "Either the electrode is not sparking at the burner or gas is not reaching "
                "it. A cracked ceramic igniter, a wet electrode or a clogged orifice will "
                "do it. Cleaning and testing usually identifies which in a few minutes.",
            ),
            (
                "Why is my flame yellow instead of blue?",
                "Yellow, sooty flame means the burner is not getting enough air. Clogged "
                "ports, a misaligned cap or a dirty orifice are the usual causes. It should "
                "be corrected before the burner is used again, because incomplete "
                "combustion produces carbon monoxide.",
            ),
            (
                "Can you fix a smooth-top stove with a cracked glass surface?",
                "We cannot repair glass, only replace the cooktop surface, and on many "
                "models that costs more than the stove is worth. If the crack is over an "
                "element, stop using that zone. We will test the elements and give you a "
                "straight answer.",
            ),
            (
                "My stove smells like gas when I turn a burner on. Is that dangerous?",
                "A short smell at ignition can be normal. A lasting smell, a hiss or gas "
                "near a knob means a leak. Turn the burner off, open a window, and do not "
                "use the stove until a technician inspects the valve and connection.",
            ),
        ],
    },
    "range": {
        "blurb": (
            "Freestanding, slide-in and dual-fuel ranges: oven heat, self-clean, "
            "convection, control boards and gas conversion."
        ),
        "intro": (
            "A range ties an oven and a cooktop into one chassis, so failures often cross "
            "between them: a weak terminal block, a control board that governs both "
            "halves, a self-clean cycle that trips a thermal cutout. We repair "
            "freestanding, slide-in, drop-in, dual-fuel and pro-style ranges as complete "
            "units."
        ),
        "symptoms": [
            "Oven and cooktop dead together",
            "Oven runs hot or too cool",
            "Self-clean cycle trips the breaker",
            "Convection fan loud or stopped",
            "Bake element cold, broil fine",
            "Range wobbles or door misaligned",
            "Control board beeps and resets",
            "Gas burners weak after conversion",
            "Terminal block scorched or melted",
            "Oven door sits crooked, leaks heat",
        ],
        "paras": [
            (
                "A range is one appliance with two halves, which is why the interesting "
                "faults involve both. A scorched terminal block, where the power cord "
                "meets the range, can kill the whole unit or make the oven die while the "
                "cooktop still works. On dual-fuel models the gas cooktop and electric oven "
                "share a control board but not a power path, and a technician needs to know "
                "which side is fed from which supply. Leveling matters more than it sounds: "
                "a range out of level lets oven racks slide, door gaskets leak and "
                "convection fans rub. We check the cord and block, verify both supplies, "
                "level the unit on its feet and test the door seal before moving to the "
                "controls."
            ),
            (
                "Self-clean runs an oven at temperatures well above normal baking, and it "
                "exposes weak parts. A heating element that worked at 400°F can open at "
                "850°F, a thermal cutout trips and the range shuts down mid-cycle, or a "
                "door lock motor jams and the oven stays locked. We let the unit cool, "
                "release the lock, and test the element, sensor and lock assembly. "
                "Convection fans run during self-clean and bake, so a noisy bearing turns "
                "up then. Oven temperature accuracy is checked with a thermocouple at the "
                "center rack, because thermostats and sensors drift and a bake that runs "
                "hot may actually be a calibration problem or a failing probe."
            ),
            (
                "Pro-style ranges from Viking, Wolf, Thermador and KitchenAid use heavier "
                "components but the same diagnostic logic, and parts can be slower to "
                "source, so an accurate diagnosis on the first visit saves time. Slide-in "
                "and drop-in ranges are built into the cabinetry and often have controls at "
                "the front; removal needs care with the counter and the anti-tip bracket. "
                "When a range is converted from natural gas to propane, the orifices must "
                "match the fuel and the regulator is set accordingly. Burners that run "
                "poorly after a conversion often got the wrong kit or left the regulator "
                "in its original position. Control boards on modern ranges talk to both "
                "halves, so we check board power and harness connections before condemning "
                "the board."
            ),
        ],
        "faq": [
            (
                "Why did my whole range go dead when the cooktop was fine?",
                "Look at the terminal block behind the drawer or the breaker feeding the "
                "range. A loose cord connection or a burned block cuts power to everything. "
                "The cooktop and oven share that feed on most freestanding ranges.",
            ),
            (
                "Can you convert my range from natural gas to propane?",
                "Yes, with the correct orifice kit for that model. The regulator also has "
                "to be changed or adjusted, and the burners checked for flame quality "
                "afterward. We will not do a partial conversion that leaves the regulator "
                "set for the wrong gas.",
            ),
            (
                "My oven door is locked after a self-clean cycle. What now?",
                "Stop forcing it. The lock motor holds until the oven cools below a set "
                "temperature, then releases. If it stays locked for hours, the lock switch "
                "or motor has failed, and we release it without bending the latch or "
                "cracking the door.",
            ),
            (
                "Why does my slide-in range rock when I open the door?",
                "Slide-in ranges sit on adjustable legs and often a rear roller or bracket. "
                "If the legs are not set, the weight of the door tips the chassis forward. "
                "We level and secure the unit at the anti-tip bracket so it does not move "
                "in use.",
            ),
        ],
    },
    "cooktop": {
        "blurb": (
            "Built-in gas, radiant glass and induction cooktops: sealed burners, jets, "
            "coils and touch controls."
        ),
        "intro": (
            "Built-in cooktops have no oven to share a chassis with, so the diagnosis is "
            "narrow: gas delivery at the jet, power at the element, or the touch panel "
            "that runs an induction surface. We work on sealed-burner gas, radiant glass "
            "and induction cooktops set into counters."
        ),
        "symptoms": [
            "Induction zone won't heat a pan",
            "Touch controls dead or beeping",
            "Gas burner flame too small",
            "Jet clogged or flame uneven",
            "Glass top cracked or discolored",
            "Radiant zone heats only partly",
            "Cooktop sits above counter edge",
            "Downdraft fan noisy or dead",
            "Burner won't simmer low enough",
            "Induction pan detection error",
        ],
        "paras": [
            (
                "A gas cooktop makes a small, precise flame, and almost every complaint "
                "about weak or uneven fire ends at the jet. Sealed burners use a brass "
                "orifice under the cap, and a speck of debris or a dent blocks it enough "
                "to change the flame. We remove the cap and burner head, clean the "
                "orifice, check the spark electrode, and test burners at low and high. "
                "A cooktop that will not simmer low enough usually has a valve that is "
                "worn or the wrong jet for the gas being used. Downdraft models add a fan "
                "and a vent that can pull the flame sideways when the fan runs; we check "
                "the fan motor, the filter and the vent path, and make sure the flame is "
                "stable with the fan on."
            ),
            (
                "Radiant glass cooktops hide the heating element under a ceramic surface, "
                "so diagnosis depends on the meter, not the eye. A zone that warms only "
                "in the middle has usually lost part of the element, while a zone that "
                "does nothing may be the element, the thermal limiter or the infinite "
                "switch. We test resistance and voltage at each zone and check the "
                "limiter. Glass that is cracked or delaminated is a replacement surface, "
                "not a repair, and it should not be used over a live element. Scratches "
                "and discoloration are cosmetic unless the dark spot is burned residue; "
                "those clean off with the right cleaner and a little patience."
            ),
            (
                "Induction cooktops are electronic appliances, not heating appliances. A "
                "coil under the glass creates a magnetic field, the induction board drives "
                "the coil, and the touch panel sets the power. When one zone stops "
                "recognizing pans, the likely suspects are the pan itself, the coil, the "
                "board channel or a cracked sensor under the glass. We test each zone with "
                "a known steel pan before opening the unit. Installation also matters: a "
                "cooktop needs the right cut-out and clearance, and a replacement surface "
                "that overhangs the opening or sits above the counter can trap heat and "
                "crack. Built-in units also need a breaker sized for the model, and a "
                "hard-wired cooktop with a loose connection will behave like a failing "
                "board."
            ),
        ],
        "faq": [
            (
                "Why does my induction cooktop reject a pan that used to work?",
                "Induction needs a magnetic steel base of the right size and flatness. A "
                "pan that warped, a new pan that is not induction-compatible, or a zone "
                "sensor that failed will all produce the message. Try a known good steel "
                "pan on the zone before calling.",
            ),
            (
                "Can a cracked glass cooktop be repaired?",
                "No. The ceramic glass is a single pane and cannot be patched or glued "
                "safely. The cooktop surface has to be replaced, and if the crack runs over "
                "an element the zone should stay off until it is. We check parts "
                "availability for your model.",
            ),
            (
                "Why is one gas burner on my cooktop weaker than the others?",
                "A blocked jet, a cap not seated flat or a kinked supply line will reduce "
                "gas to that burner alone. Since the other burners work, the main supply "
                "is fine. We pull the burner head and clean the orifice.",
            ),
            (
                "My cooktop overhangs the counter. Is that a problem?",
                "It can be. A cooktop should sit in its cut-out with the proper gasket and "
                "clearance to combustibles. Overhang or a cut-out that is too large lets "
                "heat and steam into the cabinet and can stress the glass. We check "
                "fitment before replacing a unit.",
            ),
        ],
    },
    "garbage-disposal": {
        "blurb": (
            "Disposers that hum, won't start, leak or need replacing under the sink."
        ),
        "intro": (
            "A disposer is a motor, a grinding plate and a switch, so the list of "
            "failures is short. If it hums, the flywheel is jammed; if it does nothing, "
            "the overload, wall switch or breaker is open. We repair and replace "
            "under-sink disposers."
        ),
        "symptoms": [
            "Hums but won't spin",
            "Dead when switch flipped",
            "Trips breaker or overload reset",
            "Leaks under the sink",
            "Water backs up into sink",
            "Grinds slowly or makes clatter",
            "Only works when button held",
            "Smells sour or drains slowly",
            "Dishwasher won't drain through it",
            "Unit rusted or leaking from housing",
        ],
        "paras": [
            (
                "A disposer that hums without turning is jammed, not dead. The motor is "
                "trying and the flywheel is stuck on a bone, a piece of glass, or a spoon "
                "handle. The overload button on the bottom has usually tripped by the time "
                "anyone calls, and resetting it only works if the obstruction is cleared "
                "first. We switch off the breaker, free the flywheel with the proper "
                "wrench, remove what is stuck and test the motor under load. A unit that "
                "has been reset repeatedly after a jam may have a burned winding or a "
                "failed start switch, and then the answer is replacement. Nothing gets "
                "reached through the drain opening by hand; the power is off before the "
                "tech touches it."
            ),
            (
                "Leaks under the sink come from three places: the sink flange, the "
                "dishwasher inlet, or the motor housing itself. The flange seal dries out "
                "and weeps around the rim, the inlet hose clamp loosens, and a cracked "
                "housing means the unit is finished. A common mistake on a new "
                "installation is leaving the knockout plug in the dishwasher inlet, which "
                "blocks the dishwasher drain until the sink backs up. Continuous-feed "
                "disposers run from a wall switch; batch-feed models start with a cover "
                "and a handle that must be seated before the motor turns. If the wall "
                "switch or the switch cord is bad, the unit will seem dead even though the "
                "motor is fine."
            ),
            (
                "Some things do not belong in a disposer no matter how strong the motor: "
                "hard bones in quantity, coffee grounds in bulk, pasta and rice that "
                "swell, grease, fibrous skins, and anything plastic or metallic. Eggshells "
                "and citrus peels are fine in small amounts with plenty of water, but they "
                "do not clean the unit the way people think. A sour smell is usually "
                "residue in the grind chamber or a slow drain, not a motor problem. When a "
                "disposer is seized or rusted through, we replace it with a same-size unit "
                "so the existing sink flange and drain plumbing line up, and we test for "
                "leaks at every connection."
            ),
        ],
        "faq": [
            (
                "My disposer hums but won't spin. Do I need a new one?",
                "Not necessarily. A hum is the motor running against a jam. After the "
                "power is off, the flywheel can usually be freed and the obstruction pulled "
                "out. If the motor still hums with the chamber clear, the start switch or "
                "winding has failed.",
            ),
            (
                "Why does water stand in the bottom of my sink after running the disposer?",
                "The drain line beyond the disposer is partly blocked, most often at the "
                "trap or the P-trap arm. The disposer is not a pump and cannot push past a "
                "clog. Clearing the drain and testing the flow is the first step.",
            ),
            (
                "Is it safe to use a plunger on a sink with a disposer?",
                "Only gently, and never with the disposer running. Hard plunging can push "
                "water past the flange seal or damage the housing. If the sink is holding "
                "water, shut off the breaker and let a technician clear the line.",
            ),
            (
                "How do I know if I have a batch-feed disposer?",
                "Batch-feed models have a stopper or cover that activates the motor when "
                "it is seated into the opening. Continuous-feed units have a wall switch. "
                "Batch feeders have an overload reset and a start switch that fails more "
                "often because the mechanism sits under the opening.",
            ),
        ],
    },
    "ice-maker": {
        "blurb": (
            "Standalone ice machines and fridge ice makers: no ice, thin cubes, leaks "
            "and water problems."
        ),
        "intro": (
            "Ice makers fail on the water side, the fill side or the cold side, and the "
            "symptom usually says which. No ice at all points to water supply or the "
            "inlet valve; thin, hollow or cloudy cubes point to fill time, filter or "
            "temperature. We service freestanding machines and refrigerator assemblies."
        ),
        "symptoms": [
            "No ice at all",
            "Cubes small, thin or hollow",
            "Ice cloudy or tastes off",
            "Water leaking in the freezer",
            "Ice clumped into one block",
            "Auger runs, no ice moves",
            "Machine freezes up solid",
            "Fridge side stops making ice",
            "Ice maker won't cycle or fill",
            "Black specks or slime in bin",
        ],
        "paras": [
            (
                "Before any ice maker is opened, the water supply gets checked. A saddle "
                "valve that has corroded shut, a kinked copper line, a clogged inlet "
                "screen or a filter past its change date will stop the unit just as "
                "surely as a bad valve. The inlet solenoid opens for a few seconds per "
                "cycle, and when it sticks or loses its coil the tray never fills. Water "
                "pressure matters too: household pressure below roughly 20 psi makes slow "
                "or small cubes on most units, and a filter can drop that further. We "
                "measure flow at the inlet, inspect the valve and screen, and replace the "
                "filter if it is overdue, since a new valve behind a blocked filter is "
                "wasted money."
            ),
            (
                "In a refrigerator, the maker assembly fails in ways the kitchen can see. "
                "The fill tube ices shut when the freezer is set too cold or the water "
                "valve dribbles, and then water runs down the inside of the freezer door "
                "instead of into the tray. The heater in the mold, the thermostat and the "
                "module all share the cycle, and a failed heater leaves the ice stuck "
                "until the arm bends or the motor strips its gear. An auger that runs "
                "without delivering ice has usually lost its auger motor or has a frozen "
                "bucket. When the ice bin is solid, we find the leak or the defrost fault "
                "that caused it rather than breaking the block out with a knife."
            ),
            (
                "Standalone and undercounter ice machines are small refrigeration systems, "
                "so they need the condenser cleaned, the fan running and the bin sealed "
                "from warm air. A machine that freezes into one sheet has a water leak, a "
                "failed curtain or a bin thermostat that never stops the cycle. Scale "
                "builds up on the evaporator and in the water sump, and that is what makes "
                "cubes cloudy or oddly shaped; cleaning with the manufacturer's scale "
                "remover restores most of it. Mold and slime in the bin and the water "
                "lines is a cleaning job, but it often means the drain is trapped or not "
                "sloped. Every machine we visit gets the drain checked, because most "
                "ice-machine problems are really drainage or airflow."
            ),
        ],
        "faq": [
            (
                "Why are my ice cubes hollow or undersized?",
                "The tray is not filling long enough or the water is not getting to it fast "
                "enough. A clogged filter, low supply pressure or a partially closed saddle "
                "valve are the usual causes. A worn inlet valve can do it too.",
            ),
            (
                "Water is pooling in the bottom of my freezer under the ice maker. What causes that?",
                "Usually a fill tube that has iced over or an inlet valve that drips between "
                "cycles. The water overflows the mold and runs down the wall. Fix it soon, "
                "because the drain will freeze and bind the ice.",
            ),
            (
                "Can you clean a slimy or scaled ice machine, or does it need replacing?",
                "It can be cleaned. Scale on the evaporator comes off with an acid cleaner "
                "made for ice machines, and the bin, chute and water lines can be washed "
                "and sanitized. If the evaporator is pitted or the cabinet is rusted "
                "through, cleaning will not hold.",
            ),
            (
                "My refrigerator's ice maker stopped after I changed the water filter. What went wrong?",
                "Air in the line after a filter change is common and clears in a few "
                "cycles. If it stays dry, the filter may be seated wrong or bypassing, or "
                "the inlet screen got pushed full of carbon dust. We check flow at the "
                "maker.",
            ),
        ],
    },
    "freezer": {
        "blurb": (
            "Chest and upright freezers: won't freeze, frost, defrost failures, gaskets "
            "and compressor problems."
        ),
        "intro": (
            "A freezer that stops freezing spoils food fast, and the cause is usually one "
            "of four things: the start relay, the evaporator fan, the defrost system or a "
            "door gasket. We repair chest and upright freezers, both manual-defrost and "
            "frost-free."
        ),
        "symptoms": [
            "Won't freeze, food stays soft",
            "Thick frost on the walls",
            "Ice on ceiling and door",
            "Compressor clicks then stops",
            "Runs nonstop, never cycles",
            "Warm some days, cold others",
            "Lid or door won't seal",
            "Water pooling under the unit",
            "Evaporator fan noisy, weak airflow",
            "Freezer stuck in defrost",
        ],
        "paras": [
            (
                "When a freezer stops freezing, the sound of the compressor tells you a "
                "lot. A click and a hum with no run means the start relay or the overload "
                "is tripping, sometimes the run capacitor, sometimes a failing compressor. "
                "If the compressor runs steadily but the food thaws, the evaporator fan is "
                "often at fault, or the coil is iced over and air cannot reach the "
                "cabinet. Chest freezers have no fan in the main compartment, so a warm "
                "chest usually points to the compressor, a refrigerant leak or a "
                "thermostat that never calls for cooling. Testing amp draw and relay "
                "operation before ordering a compressor keeps the repair honest, because a "
                "seized compressor is not worth changing on an old chest."
            ),
            (
                "Frost-free upright freezers run a defrost cycle that many owners only "
                "notice when it fails. A heater, a defrost thermostat and a timer or "
                "control module take turns melting the frost off the evaporator, and the "
                "water runs to a drain pan. When the heater opens or the thermostat sticks, "
                "frost builds on the coil until airflow stops and the freezer warms; the "
                "frost pattern across the coil is the giveaway. When the defrost cycle "
                "never ends, the freezer stays mild and the food thaws while the fan runs. "
                "We test the heater, the bimetal thermostat and the drain path, because a "
                "clogged drain in a frost-free unit makes ice on the freezer floor and can "
                "break the heater."
            ),
            (
                "Door and lid seals fail slowly, so the first sign is usually frost along a "
                "corner or a compressor that never shuts off. Gaskets harden, hinge pins "
                "wear and a lid that has gone out of square leaves a gap at one end. We "
                "replace the gasket, adjust the hinge and check the unit is level, since a "
                "chest freezer that sits uneven lets the lid rest on one side. "
                "Manual-defrost freezers are not broken when frost gets thick; they need "
                "to be emptied and defrosted before the ice insulates the walls. "
                "Temperature swings with no obvious frost often point to a thermostat, a "
                "thermistor or a control board that reads the cabinet wrong."
            ),
        ],
        "faq": [
            (
                "Why does my chest freezer run all the time but stay warm?",
                "The compressor may be running without pumping, or the thermostat may never "
                "be satisfied. It can also be a slow refrigerant leak, which shows as a warm "
                "cabinet and a coil that does not frost evenly. Testing amp draw and frost "
                "pattern tells us which.",
            ),
            (
                "How much frost is normal in a manual-defrost freezer?",
                "A thin dusting is normal. Once frost is a quarter inch thick or more, it "
                "insulates the walls and the unit works harder and freezes less. That is "
                "the point to empty it, unplug it and let it defrost.",
            ),
            (
                "Can you replace the door seal on an upright freezer?",
                "Yes, on most models the gasket presses into a channel or is held with a "
                "few screws. The door has to come off some hinges to do it. We fit the seal "
                "and check the door pulls closed evenly along the whole edge.",
            ),
            (
                "Why is there water on the floor in front of my frost-free freezer?",
                "The defrost drain is blocked or the drain pan is cracked or shifted. Water "
                "that should evaporate from the pan ends up on the floor. Clearing the "
                "drain and checking the pan and heater solves most of these.",
            ),
        ],
    },
}
