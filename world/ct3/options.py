from __future__ import annotations
from dataclasses import dataclass
from Options import PerGameCommonOptions, Range, Choice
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

    default = 80

class Goal(Choice):
    """
    What is needed to complete the game.
    Class S Licenses requires $5,000 in arcade mode on each map.
    Crazy X S-S requires completing all Crazy X missions.
    Crazy X Level 3 requires completing 3-A, 3-B, and S-S.
    """

    display_name = "Goal"

    option_class_s_licenses = 0
    option_crazy_x_ss = 1
    option_crazy_x_lvl_3 = 2

class SSUnlock(Choice):
    """
    What is needed to unlock Crazy X mission S-S.
    Vanilla: Complete 3-A and 3-B
    Destinations: Find a percentage of Small Apple destinations
    Both: Complete 3-A and 3-B, and find Small Apple destinations
    """

    display_name = "CX S-S Unlock Condition"

    option_vanilla = 0
    option_destinations = 1
    option_both = 2

class Lvl3Unlock(Choice):
    """
    What is needed to unlock Crazy X missions 3-A and 3-B.
    Vanilla: Complete all left-side level 2 missions to unlock 3-A, and right-side for 3-B
    Destinations: Find a percentage of West Coast and Glitter Oasis destinations to unlock 3-A and 3-B respectively.
    Both: Complete level 2 missions and find destinations.
    """

    display_name = "CX Level 3 Unlock Conditions"

    option_vanilla = 0
    option_destinations = 1
    option_both = 2

class DestinationPercentage(Range):
    """
    What percentage of destinations are needed to unlock missions 3-A, 3-B, and S-S.
    Does nothing if S-S Unlock and Level 3 Unlock are set to Vanilla.
    """

    display_name = "Level 3 Destination Percentage"

    range_start = 1
    range_end = 100

    default = 75


@dataclass
class CT3Options(PerGameCommonOptions):
    starting_destinations: StartingDestinations
    junk_customers: JunkCustomers
    goal: Goal
    ss_unlock: SSUnlock
    lvl3_unlock: Lvl3Unlock
    destination_percentage: DestinationPercentage

def choose_starting_destinations(world: CT3World) -> list[str]:
    dests = items.ALL_DEST_NAMES.copy()
    world.random.shuffle(dests)
    return [dests.pop() for _ in range(world.options.starting_destinations)]

def choose_disabled_customers(world:  CT3World) -> list[str]:
    valid_locations = [
        name for name in locations.ALL_PICKUP_NAMES
        if name not in locations.UNUSED_LOCATION_NAMES
    ]

    # make sure we leave at least one reachable customer in sphere 0
    wc_sphere_0 = [
        locations.WC_PICKUP_NAMES[i] for i in range(len(lists.WC_PICKUPS))
        if {
            items.WC_DEST_NAMES[j] for j in lists.WC_PICKUPS[i]["dests"][0]
        }.issubset(world.starting_destinations)
    ]
    go_sphere_0 = [
        locations.GO_PICKUP_NAMES[i] for i in range(len(lists.GO_PICKUPS))
        if {
            items.GO_DEST_NAMES[j] for j in lists.GO_PICKUPS[i]["dests"][0]
        }.issubset(world.starting_destinations)
    ]
    sa_sphere_0 = [
        locations.SA_PICKUP_NAMES[i] for i in range(len(lists.SA_PICKUPS))
        if {
            items.SA_DEST_NAMES[j] for j in lists.SA_PICKUPS[i]["dests"][0]
        }.issubset(world.starting_destinations)
    ]
    sphere_0 = [
        name for name in wc_sphere_0 + go_sphere_0 + sa_sphere_0
        if name in valid_locations
    ]
    safe_customer = world.random.choice(sphere_0)
    valid_locations.remove(safe_customer)

    itemCount = len(items.ALL_ITEMS) - len(items.JUNK_NAMES) - len(world.starting_destinations)
    locationCount = len(locations.ALL_LOCATIONS) - len(locations.UNUSED_LOCATION_NAMES)
    if world.options.goal == 1: locationCount -= 1
    fillerCount = locationCount - itemCount

    world.random.shuffle(valid_locations)
    return [valid_locations.pop() for _ in range(fillerCount - world.options.junk_customers)]