from __future__ import annotations
from dataclasses import dataclass
from Options import PerGameCommonOptions, Range
from . import items, locations, lists
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import CT3World

class StartingDestinations(Range):
    """
    How many of the 110 destinations to be given to the player at the start of the game.
    """

    display_name = "Starting Destinations"

    range_start = 1
    range_end = 110

    default = 15

class JunkCustomers(Range):
    """
    Number of junk customers in the pool.
    Removes extra customers from the pool until there are this many more customers than items.
    Maximum is 1,000 minus (number of items in pool). Numbers above that point will be clamped.
    """

    display_name = "Junk Customers"

    range_start = 0
    range_end = 1000

    default = 100

@dataclass
class CT3Options(PerGameCommonOptions):
    starting_destinations: StartingDestinations
    junk_customers: JunkCustomers

def choose_starting_destinations(world: CT3World) -> list[str]:
    dests = items.DESTINATIONS.copy()
    world.random.shuffle(dests)
    return [dests.pop() for _ in range(world.options.starting_destinations)]

def choose_disabled_customers(world:  CT3World) -> list[str]:
    valid_locations = [
        name for name in locations.ALL_LOCATIONS
        if name not in locations.UNUSED_LOCATIONS
    ]

    # make sure we leave at least one reachable customer in sphere 0
    wc_sphere_0 = [
        locations.WC_PICKUP_LOCATIONS[i] for i in range(lists.WC_PICKUP_COUNT)
        if {
            items.WC_DEST_NAMES[j] for j in lists.WC_PICKUP_DESTINATIONS[i]
        }.issubset(world.starting_destinations)
    ]
    go_sphere_0 = [
        locations.GO_PICKUP_LOCATIONS[i] for i in range(lists.GO_PICKUP_COUNT)
        if {
            items.GO_DEST_NAMES[j] for j in lists.GO_PICKUP_DESTINATIONS[i]
        }.issubset(world.starting_destinations)
    ]
    sa_sphere_0 = [
        locations.SA_PICKUP_LOCATIONS[i] for i in range(lists.SA_PICKUP_COUNT)
        if {
            items.SA_DEST_NAMES[j] for j in lists.SA_PICKUP_DESTINATIONS[i]
        }.issubset(world.starting_destinations)
    ]
    sphere_0 = [
        name for name in wc_sphere_0 + go_sphere_0 + sa_sphere_0
        if name in valid_locations
    ]
    safe_customer = world.random.choice(sphere_0)
    valid_locations.remove(safe_customer)

    itemCount = len(items.ALL_ITEMS) - len(items.JUNK) - len(world.starting_destinations)
    locationCount = len(locations.ALL_LOCATIONS) - len(locations.UNUSED_LOCATIONS)
    fillerCount = locationCount - itemCount

    world.random.shuffle(valid_locations)
    return [valid_locations.pop() for _ in range(fillerCount - world.options.junk_customers)]