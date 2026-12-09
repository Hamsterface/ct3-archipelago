from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import HasAll

from . import lists, items, locations

if TYPE_CHECKING:
    from .world import CT3World


def set_rules(world: CT3World) -> None:
    for i in range(lists.WC_PICKUP_COUNT):
        if i in lists.UNUSED_PICKUPS["wc"]: continue
        if locations.WC_PICKUP_LOCATIONS[i] in world.disabled_customers: continue
        location = world.get_location(locations.WC_PICKUP_LOCATIONS[i])
        dests_needed = lists.WC_PICKUP_DESTINATIONS[i]
        items_needed = [items.WC_DEST_NAMES[d] for d in dests_needed]
        world.set_rule(location, HasAll(*items_needed))

    for i in range(lists.GO_PICKUP_COUNT):
        if i in lists.UNUSED_PICKUPS["go"]: continue
        if locations.GO_PICKUP_LOCATIONS[i] in world.disabled_customers: continue
        location = world.get_location(locations.GO_PICKUP_LOCATIONS[i])
        dests_needed = lists.GO_PICKUP_DESTINATIONS[i]
        items_needed = [items.GO_DEST_NAMES[d] for d in dests_needed]
        world.set_rule(location, HasAll(*items_needed))

    for i in range(lists.SA_PICKUP_COUNT):
        if i in lists.UNUSED_PICKUPS["sa"]: continue
        if locations.SA_PICKUP_LOCATIONS[i] in world.disabled_customers: continue
        location = world.get_location(locations.SA_PICKUP_LOCATIONS[i])
        dests_needed = lists.SA_PICKUP_DESTINATIONS[i]
        items_needed = [items.SA_DEST_NAMES[d] for d in dests_needed]
        world.set_rule(location, HasAll(*items_needed))


def set_completion_condition(world: CT3World):
    # todo: currently expects player to find all destinations before beating the game
    # right now the completion goal is to get S rank in arcade mode, which doesn't require
    # nearly this many, so should be adjusted
    world.set_completion_rule(HasAll(*items.DESTINATIONS))