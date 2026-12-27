from __future__ import annotations

from BaseClasses import Item, ItemClassification

from . import lists

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .world import CT3World

MAX_DESTINATION = 50

WC_DEST_NAMES = ["West Coast " + name for name in lists.WC_DESTINATIONS]
GO_DEST_NAMES = ["Glitter Oasis " + name for name in lists.GO_DESTINATIONS]
SA_DEST_NAMES = ["Small Apple " + name for name in lists.SA_DESTINATIONS]

ALL_DEST_NAMES = WC_DEST_NAMES + GO_DEST_NAMES + SA_DEST_NAMES

CX_LEVEL_NAMES = ["Crazy X " + name for name in lists.CRAZY_X_LEVELS if "1-" in name]

JUNK_NAMES = ["Cash"]

ALL_ITEMS = \
    {MAX_DESTINATION * 0 + i: WC_DEST_NAMES[i] for i in range(len(WC_DEST_NAMES))} | \
    {MAX_DESTINATION * 1 + i: GO_DEST_NAMES[i] for i in range(len(GO_DEST_NAMES))} | \
    {MAX_DESTINATION * 2 + i: SA_DEST_NAMES[i] for i in range(len(SA_DEST_NAMES))} | \
    {MAX_DESTINATION * 3 + i: CX_LEVEL_NAMES[i] for i in range(len(CX_LEVEL_NAMES))} | \
    {MAX_DESTINATION * 4 + i: JUNK_NAMES[i] for i in range(len(JUNK_NAMES))}

ITEM_NAME_TO_ID = { ALL_ITEMS[i]: (i + 1) for i in ALL_ITEMS.keys() }

DEFAULT_ITEM_CLASSIFICATIONS = {
    item:
        ItemClassification.filler if item in JUNK_NAMES else
        ItemClassification.progression
    for item in ALL_ITEMS.values()
}


class CT3Item(Item):
    game = "Crazy Taxi 3"


def get_filler(world: CT3World) -> str:
    return world.random.choice(JUNK_NAMES)


def create_item(world: CT3World, name: str) -> CT3Item:
    classificaton = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return CT3Item(name, classificaton, ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: CT3World) -> None:
    destinations = [item for item in ALL_DEST_NAMES]

    # start the player with random destinations
    for item in world.starting_destinations:
        destinations.remove(item)
        world.push_precollected(world.create_item(item))

    itempool: list[Item] = [world.create_item(name) for name in destinations]

    itempool += [world.create_item(name) for name in CX_LEVEL_NAMES]

    unfilled = len(world.multiworld.get_unfilled_locations(world.player))
    filler_count = unfilled - len(itempool)

    itempool += [world.create_item(get_filler(world)) for _ in range(filler_count)]


    world.multiworld.itempool += itempool
