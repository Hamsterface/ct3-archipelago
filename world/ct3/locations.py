from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

from . import lists, items

if TYPE_CHECKING:
    from .world import CT3World

# these will be replaced by better named locations
WC_PICKUP_LOCATIONS = [f"WC {pickup+1} to " + \
        ', '.join([lists.WC_DESTINATIONS[dest] for dest in lists.WC_PICKUP_DESTINATIONS[pickup]])
        for pickup in range(lists.WC_PICKUP_COUNT)]

GO_PICKUP_LOCATIONS = [f"GO {pickup+1} to " + \
        ', '.join([lists.GO_DESTINATIONS[dest] for dest in lists.GO_PICKUP_DESTINATIONS[pickup]])
        for pickup in range(lists.GO_PICKUP_COUNT)]

SA_PICKUP_LOCATIONS = [f"SA {pickup+1} to " + \
        ', '.join([lists.SA_DESTINATIONS[dest] for dest in lists.SA_PICKUP_DESTINATIONS[pickup]])
        for pickup in range(lists.SA_PICKUP_COUNT)]

ALL_LOCATIONS = \
    WC_PICKUP_LOCATIONS + \
    GO_PICKUP_LOCATIONS + \
    SA_PICKUP_LOCATIONS

LOCATION_NAME_TO_ID = {
    ALL_LOCATIONS[i]: (i + 1) for i in range(len(ALL_LOCATIONS))
}

UNUSED_LOCATIONS = [
    name for name in ALL_LOCATIONS
    if name in [WC_PICKUP_LOCATIONS[i] for i in lists.UNUSED_PICKUPS["wc"]]
    or name in [GO_PICKUP_LOCATIONS[i] for i in lists.UNUSED_PICKUPS["go"]]
    or name in [SA_PICKUP_LOCATIONS[i] for i in lists.UNUSED_PICKUPS["sa"]]
]

class CT3Location(Location):
    game = "Crazy Taxi 3"


def create_locations(world: CT3World) -> None:
    menu = world.get_region("Menu")
    wc_region = world.get_region("West Coast")
    go_region = world.get_region("Glitter Oasis")
    sa_region = world.get_region("Small Apple")

    # remove unused and disabled customers from pool
    valid_locations = [
        name for name in ALL_LOCATIONS
        if name not in UNUSED_LOCATIONS
        and name not in world.disabled_customers
    ]

    wc_region.add_locations({name: LOCATION_NAME_TO_ID[name] for name in WC_PICKUP_LOCATIONS if name in valid_locations})
    go_region.add_locations({name: LOCATION_NAME_TO_ID[name] for name in GO_PICKUP_LOCATIONS if name in valid_locations})
    sa_region.add_locations({name: LOCATION_NAME_TO_ID[name] for name in SA_PICKUP_LOCATIONS if name in valid_locations})