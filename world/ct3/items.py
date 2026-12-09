from __future__ import annotations

from BaseClasses import Item, ItemClassification

from . import lists

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import CT3World


WC_DEST_NAMES = ["West Coast " + name for name in lists.WC_DESTINATIONS]
GO_DEST_NAMES = ["Glitter Oasis " + name for name in lists.GO_DESTINATIONS]
SA_DEST_NAMES = ["Small Apple " + name for name in lists.SA_DESTINATIONS]

DESTINATIONS = WC_DEST_NAMES + GO_DEST_NAMES + SA_DEST_NAMES

JUNK = ["Cash"]

ALL_ITEMS = \
    DESTINATIONS + \
    JUNK

ITEM_NAME_TO_ID = { ALL_ITEMS[i]: (i + 1) for i in range(len(ALL_ITEMS)) }

DEFAULT_ITEM_CLASSIFICATIONS = {
    item:
        ItemClassification.filler if item in JUNK else
        ItemClassification.progression
    for item in ALL_ITEMS
}


class CT3Item(Item):
    game = "Crazy Taxi 3"


def get_filler(world: CT3World) -> str:
    return "Cash"


def create_item(world: CT3World, name: str) -> CT3Item:
    classificaton = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return CT3Item(name, classificaton, ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: CT3World) -> None:
    destinations = DESTINATIONS.copy()

    # start the player with random destinations
    for item in world.starting_destinations:
        destinations.remove(item)
        world.push_precollected(world.create_item(item))

    itempool: list[Item] = [world.create_item(name) for name in destinations]

    unfilled = len(world.multiworld.get_unfilled_locations(world.player))
    filler_count = unfilled - len(itempool)

    itempool += [world.create_item("Cash") for _ in range(filler_count)]


    world.multiworld.itempool += itempool
