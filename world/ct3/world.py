from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import items, locations, regions, rules, web_world
from . import options as ct3_options


class CT3World(World):
    """
    Crazy Taxi 3 is an arcade delivery racing game where you collect fares by driving customers around the city.
    Collect items by taking fares to their destinations; collect available destinations as items.
    """

    game = "Crazy Taxi 3"

    web = web_world.CT3WebWorld()

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = "Menu"

    options_dataclass = ct3_options.CT3Options
    options: ct3_options.CT3Options

    starting_destinations: list[str] = []
    disabled_customers: list[str] = []


    def generate_early(self):
        self.starting_destinations = ct3_options.choose_starting_destinations(self)
        self.disabled_customers = ct3_options.choose_disabled_customers(self)


    def create_regions(self) -> None:
        regions.create_regions(self)
        locations.create_locations(self)


    def set_rules(self) -> None:
        rules.set_rules(self)
        rules.set_completion_condition(self)


    def create_items(self) -> None:
        items.create_all_items(self)


    def create_item(self, name: str) -> items.CT3Item:
        return items.create_item(self, name)


    def get_filler_item_name(self) -> str:
        return items.get_filler(self)


    def fill_slot_data(self) -> Mapping[str, Any]:
        return {
            "disabled_customers": [locations.LOCATION_NAME_TO_ID[name] for name in self.disabled_customers],
            "settings":
            {
                "goal": int(self.options.goal),
                "ss_unlock": int(self.options.ss_unlock),
                "lvl3_unlock": int(self.options.lvl3_unlock),
                "destination_percentage": int(self.options.destination_percentage)
            }
        }