from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import CT3World


def create_regions(world: CT3World):
    menu_region = Region("Menu", world.player, world.multiworld)

    wc_region = Region("West Coast", world.player, world.multiworld)
    go_region = Region("Glitter Oasis", world.player, world.multiworld)
    sa_region = Region("Small Apple", world.player, world.multiworld)
    cx_region = Region("Crazy X", world.player, world.multiworld)

    world.multiworld.regions += [menu_region, wc_region, go_region, sa_region, cx_region]

    menu_region.connect(wc_region, "Enter West Coast")
    menu_region.connect(go_region, "Enter Glitter Oasis")
    menu_region.connect(sa_region, "Enter Small Apple")
    menu_region.connect(cx_region, "Play Crazy X")