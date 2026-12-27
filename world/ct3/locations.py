from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

from . import lists, items

if TYPE_CHECKING:
    from .world import CT3World

MAX_CUSTOMER = 350

# these will be replaced by better named locations
WC_PICKUP_NAMES = [f"WC {"invalid" if "invalid" in lists.WC_PICKUPS[pickup] else pickup+1} to " + \
        ', '.join([lists.WC_DESTINATIONS[dest] for dest in lists.WC_PICKUPS[pickup]["dests"][0]])
        for pickup in range(len(lists.WC_PICKUPS))]

GO_PICKUP_NAMES = [f"GO {"invalid" if "invalid" in lists.GO_PICKUPS[pickup] else pickup+1} to " + \
        ', '.join([lists.GO_DESTINATIONS[dest] for dest in lists.GO_PICKUPS[pickup]["dests"][0]])
        for pickup in range(len(lists.GO_PICKUPS))]

SA_PICKUP_NAMES = [f"SA {"invalid" if "invalid" in lists.SA_PICKUPS[pickup] else pickup+1} to " + \
        ', '.join([lists.SA_DESTINATIONS[dest] for dest in lists.SA_PICKUPS[pickup]["dests"][0]])
        for pickup in range(len(lists.SA_PICKUPS))]

ALL_PICKUP_NAMES = WC_PICKUP_NAMES + GO_PICKUP_NAMES + SA_PICKUP_NAMES

CX_REWARD_NAMES = ["Clear Crazy X "+lists.CRAZY_X_LEVELS[i] for i in range(len(lists.CRAZY_X_LEVELS))]

ARCADE_LICENSE_NAMES = [name + " Class S License" for name in lists.MAPS]

ALL_LOCATIONS = \
    {MAX_CUSTOMER * 0 + i: WC_PICKUP_NAMES[i] for i in range(len(WC_PICKUP_NAMES))} | \
    {MAX_CUSTOMER * 1 + i: GO_PICKUP_NAMES[i] for i in range(len(GO_PICKUP_NAMES))} | \
    {MAX_CUSTOMER * 2 + i: SA_PICKUP_NAMES[i] for i in range(len(SA_PICKUP_NAMES))} | \
    {MAX_CUSTOMER * 3 + i: CX_REWARD_NAMES[i] for i in range(len(CX_REWARD_NAMES))} | \
    {MAX_CUSTOMER * 3 + 25 + i: ARCADE_LICENSE_NAMES[i] for i in range(len(ARCADE_LICENSE_NAMES))}

LOCATION_NAME_TO_ID = {ALL_LOCATIONS[i]: (i + 1) for i in ALL_LOCATIONS.keys()}

UNUSED_LOCATION_NAMES = [name for name in ALL_LOCATIONS.values() if "invalid" in name]

class CT3Location(Location):
    game = "Crazy Taxi 3"


def create_locations(world: CT3World) -> None:
    menu = world.get_region("Menu")
    wc_region = world.get_region("West Coast")
    go_region = world.get_region("Glitter Oasis")
    sa_region = world.get_region("Small Apple")
    cx_region = world.get_region("Crazy X")

    # remove unused and disabled customers from pool
    valid_locations = [
        name for name in ALL_LOCATIONS.values()
        if name not in UNUSED_LOCATION_NAMES
        and name not in world.disabled_customers
    ]

    wc_region.add_locations({name: LOCATION_NAME_TO_ID[name] for name in WC_PICKUP_NAMES if name in valid_locations})
    go_region.add_locations({name: LOCATION_NAME_TO_ID[name] for name in GO_PICKUP_NAMES if name in valid_locations})
    sa_region.add_locations({name: LOCATION_NAME_TO_ID[name] for name in SA_PICKUP_NAMES if name in valid_locations})
    if(world.options.goal == 1):
        cx_region.add_locations({name: LOCATION_NAME_TO_ID[name] for name in CX_REWARD_NAMES[:-1]})
        cx_region.add_event(CX_REWARD_NAMES[-1], "CX S-S Complete")
    else:
        cx_region.add_locations({name: LOCATION_NAME_TO_ID[name] for name in CX_REWARD_NAMES})

    wc_class_s = ARCADE_LICENSE_NAMES[0]
    go_class_s = ARCADE_LICENSE_NAMES[1]
    sa_class_s = ARCADE_LICENSE_NAMES[2]
    wc_region.add_locations({wc_class_s: LOCATION_NAME_TO_ID[wc_class_s]})
    go_region.add_locations({go_class_s: LOCATION_NAME_TO_ID[go_class_s]})
    sa_region.add_locations({sa_class_s: LOCATION_NAME_TO_ID[sa_class_s]})