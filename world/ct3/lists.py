MAPS = [
    "West Coast",
    "Glitter Oasis",
    "Small Apple"
]

WC_DESTINATIONS = [
    "Cable Car Stop Top",
    "Parthenon Museum",
    "City Library",
    "Cable Car Stop Bottom",
    "Wave & Beach",
    "West Side Beach",
    "Yacht Harbor",
    "Cafeteria",
    "Pizza Hut",
    "Square Park",
    "Popcorn Mania",
    "Bike Shop",
    "The Original Levi's Store",
    "Tower Records",
    "Kentucky Fried Chicken",
    "Church",
    "Heliport",
    "R.B. Station",
    "Baseball Stadium",
    "Pioz Park",
    "Police Station",
    "Clock Tower's Theater",
    "C.T. Hospital",
    "Sky Bank",
    "Boarder's Paradise",
    "West Mall",
    "East Mall",
    "Osmous Hotel",
    "Crown Arena",
    "Bus Terminal",
    "Look-out Tower",
    "Fire Station",
    "Central Tennis Club",
    "Used Car Shop",
    "S.C.G.P. University"
]

GO_DESTINATIONS = [
    "Bus Terminal",
    "Motel",
    "Gift Shop",
    "City's Restaurant",
    "The Church",
    "Lost Lagoon",
    "Galaxy",
    "Valhalla",
    "Sweets Sweets",
    "Niagara",
    "Rapa Nui",
    "Let's Groove",
    "Outlet Mall",
    "North Station",
    "Rock's Restaurant",
    "Rock's Picnic Area",
    "Rock's Autocamp Site",
    "Elephant Rock",
    "Rock's View",
    "Rock's Visitor Center",
    "North Gate",
    "South Gate",
    "Tackle Shop",
    "Lake's Beach",
    "Lake's Camp Site",
    "Lake Marina",
    "Pleasure Boat Stop",
    "The Dam",
    "Dam's Visitor Center",
    "Rafting Point",
    "Canyon's Picnic Site",
    "Lodge",
    "Canyon's Visitor Center",
    "South Station",
    "Canyon's Heliport",
    "Hospital",
    "Canyon's Restaurant",
    "Canyon's Campground",
    "Canyon's Overlook",
    "Pax Romana"
]

SA_DESTINATIONS = [
    "Bookstore",
    "Flower Shop",
    "Gourmet Store",
    "Karate Dojo",
    "Jazz Club",
    "Burger King",
    "University",
    "Art Museum",
    "Band Shell",
    "Boathouse",
    "Disco Club",
    "Nightclub",
    "Bowling Alley",
    "Church",
    "GAP",
    "Hard Rock Cafe",
    "Guitar Shop",
    "FAO Schwarz",
    "Opera House",
    "Hotel",
    "Central Terminal",
    "Jeweler's Shop",
    "Tempura Restaurant",
    "Chinese Restaurant",
    "Department Store",
    "Clock Tower",
    "Music Hall",
    "Stadium",
    "TV Station",
    "Crazy Times",
    "Theater",
    "Movie House",
    "Heliport",
    "Ferry Port",
    "Bus Terminal"
]

CRAZY_X_LEVELS = [
    "1-A",
    "1-B",
    "1-C",
    "1-D",
    "1-E",
    "1-F",
    "1-G",
    "1-H",
    "1-I",
    "1-J",
    "1-K",
    "1-L",
    "2-A",
    "2-B",
    "2-C",
    "2-D",
    "2-E",
    "2-F",
    "2-G",
    "2-H",
    "2-I",
    "2-J",
    "3-A",
    "3-B",
    "S-S"
]

import pkgutil,json

# another day pickups are unused currently but implemented for the future
WC_PICKUPS = json.loads(
    pkgutil.get_data(__name__, 'data/west_coast.json').decode()
)
WC_AD_PICKUPS = json.loads(
    pkgutil.get_data(__name__, 'data/west_coast_b.json').decode()
)

GO_PICKUPS = json.loads(
    pkgutil.get_data(__name__, 'data/glitter_oasis.json').decode()
)
GO_AD_PICKUPS = json.loads(
    pkgutil.get_data(__name__, 'data/glitter_oasis_b.json').decode()
)

SA_PICKUPS = json.loads(
    pkgutil.get_data(__name__, 'data/small_apple.json').decode()
)
SA_AD_PICKUPS = json.loads(
    pkgutil.get_data(__name__, 'data/small_apple_b.json').decode()
)

# some pickups are unreachable even though not disabled
# this list will be updated as more unreachable locations are discovered
INVALID_PICKUPS = [SA_PICKUPS[324]]
