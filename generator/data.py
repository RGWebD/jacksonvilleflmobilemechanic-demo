NAME = "Jacksonville's Best Mobile Mechanic"
SHORT = "Jacksonville's Best"
PHONE = "(904) 622-0872"
TEL = "+19046220872"
BASE = "https://rgwebd.github.io/jacksonvilleflmobilemechanic-demo/"
FB = "https://www.facebook.com/mobilemechanicjacksonvillefl"

AREAS = [
    # name, x, y on route sheet (0-1000 x 0-640), note
    ("Callahan", 250, 70, "r"),
    ("Springfield", 470, 250, "r"),
    ("Downtown Jacksonville", 470, 312, "l"),
    ("Avondale", 390, 362, "r"),
    ("Ortega", 360, 425, "r"),
    ("South Jacksonville", 565, 362, "r"),
    ("Orange Park", 330, 540, "r"),
    ("Atlantic Beach", 860, 290, "l"),
    ("Jacksonville Beach", 875, 420, "l"),
]
AREA_EXTRA = "Palm Coast"

SERVICES = [
  dict(slug="on-site-vehicle-repair", name="On-Site Vehicle Repair", icon="wrench",
    tag="The repair comes to the car.",
    short="Most repairs done right where the car is parked: driveway, office lot or roadside.",
    intro="The whole point is that you don't spend a day at a shop. The truck carries the diagnostic and repair equipment, so most jobs get handled where the car is parked, start to finish.",
    covers=["Honest assessment first, with options to choose from","Quality parts for the repair","Starters, alternators, water pumps and fuel pumps","Battery replacement and electrical problems","Mobile tire repair","If a job truly needs a shop lift: a reputable tow is arranged and help getting you a safe ride home"],
    signs=["The car won't start or won't stay running","A part has failed and you'd rather skip the tow","You can't take a day off to sit in a waiting room","You want a second opinion on a repair quote"],
    visit="Call, describe what the car is doing and where it is. The mechanic rolls up, finds the cause, walks you through the options and fixes it on the spot whenever the job allows.",
    symptoms=["wontstart","failed"]),
  dict(slug="diagnostics", name="Diagnostics", icon="scan",
    tag="Find the real cause before touching a wrench.",
    short="Check engine light on? Codes read, decoded and tested so the fix is the right one.",
    intro="When the check engine light comes on, the car's computer stores trouble codes, and often several at once for a single problem. Reading them is the easy part. Deciding which one is the actual cause takes testing, and no repair starts until the cause is certain.",
    covers=["On-site code reading with diagnostic equipment from the truck","Testing to confirm the real cause behind the warning light","No-start diagnostics","Electrical diagnostics","Clear explanation of what was found and what it takes to fix","Most repairs done in the same visit"],
    signs=["Check engine light is on or flashing","The car runs rough, stalls or hesitates","Fuel mileage suddenly dropped","Another shop's guess didn't fix it"],
    visit="Codes are pulled right in your driveway, then the suspect parts are tested. You hear what's wrong in plain language before any money is spent on parts.",
    symptoms=["cel","rough","wontstart"]),
  dict(slug="brake-replacement-and-repair", name="Brake Replacement & Repair", icon="brake",
    tag="Stopping is the part you can't skip.",
    short="Squeaking or grating when you slow down usually means worn pads. Fixed at your place.",
    intro="Brakes have built-in wear indicators. Squeaking or grating when you press the pedal usually means the pads are worn and rubbing the rotor. Pads tend to last around 50,000 miles, but heat, hills and driving style move that number a lot, so it's smarter to replace them before they ever get loud.",
    covers=["Brake pad replacement","Brake system inspection","Checks on rotors, pads and the rest of the system","Brake checks as part of regular tune-ups"],
    signs=["Squeak or squeal when braking","Grinding or grating from a wheel","The pedal feels soft or different","It's been a long while since the last brake check"],
    visit="Pads and brake work are done in your driveway, quickly and without a trip to the shop.",
    symptoms=["brakes"]),
  dict(slug="spark-plugs-and-ignition-coils", name="Spark Plugs & Ignition Coils", icon="plug",
    tag="The spark that starts everything.",
    short="Misfires, hard starts and rough idle often trace back to plugs or a tired coil.",
    intro="The ignition coil turns battery voltage into the jolt that fires each spark plug, and the plugs light the fuel that runs the engine. A weak battery, a failing coil or dirty, worn plugs and the whole chain struggles. It's one of the first systems checked during routine maintenance.",
    covers=["Spark plug inspection and replacement","Ignition coil testing and replacement","Battery charge check","Ignition system check as part of every tune-up"],
    signs=["Engine misfires or shakes at idle","Hard starts or long cranking","Hesitation when accelerating","Check engine light with a misfire code"],
    visit="Plugs and coils are checked and swapped on site. Usually a straightforward job that brings the engine right back.",
    symptoms=["rough","wontstart"]),
  dict(slug="engine-tune-ups", name="Engine Tune-Ups", icon="gauge",
    tag="Roughly every 30,000 miles, tailored to your car.",
    short="Plugs, filters, fluids and a full look over the engine, on a schedule that fits your car.",
    intro="A tune-up every 30,000 miles or so is the recommended rhythm, adjusted to your specific vehicle. It covers the basics and a thorough look at the engine, so a small problem gets caught and talked through before it becomes an expensive one.",
    covers=["Plugs and filters","Fluids topped off or replaced","Oil and filter changes","Tire rotation and air pressure checks","Battery charge test","Wiper blades","Full engine inspection with any bigger issues explained before work begins"],
    signs=["It's been about 30,000 miles since the last one","Fuel mileage is slipping","The engine feels sluggish","You can't remember the last tune-up"],
    visit="Schedule it for a morning at home or a day at the office. The car gets serviced where it sits.",
    symptoms=["due","rough"]),
  dict(slug="regular-vehicle-maintenance", name="Regular Vehicle Maintenance", icon="oil",
    tag="The part of driving you can control.",
    short="Oil changes, rotations, brake and battery checks that keep the car safe and reliable.",
    intro="Weather, traffic and other drivers are out of your hands. The condition of your car isn't. Regular maintenance keeps it predictable, safe for your passengers and on the road for years, with personal, friendly service built around your car.",
    covers=["Oil and filter changes","Brake system maintenance","Tire rotation and air pressure checks","Steering and alignment checks","Battery charge tests","A maintenance plan built around your vehicle"],
    signs=["Oil change sticker is past due","Tires wearing unevenly","Getting ready for a road trip","You want a mechanic who knows your car"],
    visit="Set up a regular visit and the maintenance happens in your driveway, with no shop waiting room.",
    symptoms=["due"]),
  dict(slug="used-car-inspection", name="Used Car Inspection", icon="clipboard",
    tag="Know what you're buying before you hand over the money.",
    short="Pre-purchase inspection at the seller's place: engine, body, lights, tires and brakes.",
    intro="Buying from a private seller or a lot? The inspection happens wherever the car is, in Jacksonville or out of town. Engine, bodywork, lights, tires and brakes all get checked, and you get the findings before you commit.",
    covers=["Engine check","Bodywork inspection","Lights","Tires","Brakes","A clear report on what was found"],
    signs=["You found a car on Marketplace or Craigslist","A dealer's price seems too good","You're buying out of town","You want leverage to negotiate"],
    visit="Call with the car's location and when the seller can meet. The inspection happens on site, and you get the findings before you buy.",
    symptoms=["buying"]),
]

SYMPTOMS = [
  ("brakes", "It squeaks or grinds when I brake", "brake-replacement-and-repair"),
  ("wontstart", "It won't start", "on-site-vehicle-repair"),
  ("cel", "The check engine light is on", "diagnostics"),
  ("rough", "It shakes, misfires or idles rough", "spark-plugs-and-ignition-coils"),
  ("due", "It's due for service", "engine-tune-ups"),
  ("buying", "I'm about to buy a used car", "used-car-inspection"),
  ("failed", "Something broke and I need it fixed here", "on-site-vehicle-repair"),
]
