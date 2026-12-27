from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import HasAll, Has, AtLeast, And, CanReachLocation

from . import lists, items, locations

if TYPE_CHECKING:
    from .world import CT3World


def set_rules(world: CT3World) -> None:
    # West Coast customers
    for i in range(len(lists.WC_PICKUPS)):
        pickup = lists.WC_PICKUPS[i]
        if "invalid" in pickup: continue
        if locations.WC_PICKUP_NAMES[i] in world.disabled_customers: continue

        location = world.get_location(locations.WC_PICKUP_NAMES[i])
        dests_needed = pickup["dests"][0]
        items_needed = [items.WC_DEST_NAMES[d] for d in dests_needed]
        world.set_rule(location, HasAll(*items_needed))

    # Glitter Oasis customers
    for i in range(len(lists.GO_PICKUPS)):
        pickup = lists.GO_PICKUPS[i]
        if "invalid" in pickup: continue
        if locations.GO_PICKUP_NAMES[i] in world.disabled_customers: continue

        location = world.get_location(locations.GO_PICKUP_NAMES[i])
        dests_needed = pickup["dests"][0]
        items_needed = [items.GO_DEST_NAMES[d] for d in dests_needed]
        world.set_rule(location, HasAll(*items_needed))

    # Small Apple customers
    for i in range(len(lists.SA_PICKUPS)):
        pickup = lists.SA_PICKUPS[i]
        if "invalid" in pickup: continue
        if locations.SA_PICKUP_NAMES[i] in world.disabled_customers: continue

        location = world.get_location(locations.SA_PICKUP_NAMES[i])
        dests_needed = pickup["dests"][0]
        items_needed = [items.SA_DEST_NAMES[d] for d in dests_needed]
        world.set_rule(location, HasAll(*items_needed))

    # Crazy X level 1
    for lvl in range(12):
        location = world.get_location(locations.CX_REWARD_NAMES[lvl])
        item = items.CX_LEVEL_NAMES[lvl]
        world.set_rule(location, Has(item))

    # Crazy X levels 2 through S
    reqs = {
        12:[0,1],13:[1,2],14:[2,3],15:[3,4],16:[4,5],
        17:[6,7],18:[7,8],19:[8,9],20:[9,10],21:[10,11],
        22:[12,13,14,17,18,19],
        23:[14,15,16,19,20,21],
        24:[22,23]
    }

    for lvl in reqs:
        location = world.get_location(locations.CX_REWARD_NAMES[lvl])
        reachable = And(*[CanReachLocation(locations.CX_REWARD_NAMES[i]) for i in reqs[lvl]])

        if(lvl == 24 and world.options.ss_unlock > 0):
            enoughDests = AtLeast(
                len(items.SA_DEST_NAMES) * world.options.destination_percentage // 100,
                *[Has(name) for name in items.SA_DEST_NAMES]
            )
            if(world.options.ss_unlock == 1):
                reachable = enoughDests
            elif(world.options.ss_unlock == 2):
                reachable = And(reachable, enoughDests)

        elif(lvl == 22 and world.options.lvl3_unlock > 0):
            enoughDests = AtLeast(
                len(items.WC_DEST_NAMES) * world.options.destination_percentage // 100,
                *[Has(name) for name in items.WC_DEST_NAMES]
            )
            if(world.options.lvl3_unlock == 1):
                reachable = enoughDests
            elif(world.options.lvl3_unlock == 2):
                reachable = And(reachable, enoughDests)
        
        elif(lvl == 23 and world.options.lvl3_unlock > 0):
            enoughDests = AtLeast(
                len(items.GO_DEST_NAMES) * world.options.destination_percentage // 100,
                *[Has(name) for name in items.GO_DEST_NAMES]
            )
            if(world.options.lvl3_unlock == 1):
                reachable = enoughDests
            elif(world.options.lvl3_unlock == 2):
                reachable = And(reachable, enoughDests)
        
        world.set_rule(location, reachable)

    # Arcade licenses
    # Currently expects 50% of destinations for Class S license
    wc_license = world.get_location(locations.ARCADE_LICENSE_NAMES[0])
    enoughDests = AtLeast(
        len(items.SA_DEST_NAMES) // 2,
        *[Has(name) for name in items.WC_DEST_NAMES]
    )
    world.set_rule(wc_license, enoughDests)
    
    go_license = world.get_location(locations.ARCADE_LICENSE_NAMES[1])
    enoughDests = AtLeast(
        len(items.SA_DEST_NAMES) // 2,
        *[Has(name) for name in items.GO_DEST_NAMES]
    )
    world.set_rule(go_license, enoughDests)
    
    sa_license = world.get_location(locations.ARCADE_LICENSE_NAMES[2])
    enoughDests = AtLeast(
        len(items.SA_DEST_NAMES) // 2,
        *[Has(name) for name in items.SA_DEST_NAMES]
    )
    world.set_rule(sa_license, enoughDests)



def set_completion_condition(world: CT3World):
    if(world.options.goal == 0):
        # todo: currently expects player to find 50% of each level's destinations
        # needs to be changed once more goal options are added
        wc_ready = CanReachLocation(locations.ARCADE_LICENSE_NAMES[0])
        go_ready = CanReachLocation(locations.ARCADE_LICENSE_NAMES[1])
        sa_ready = CanReachLocation(locations.ARCADE_LICENSE_NAMES[2])
        world.set_completion_rule(wc_ready & go_ready & sa_ready)
    elif(world.options.goal == 1):
        world.set_completion_rule(CanReachLocation(locations.CX_REWARD_NAMES[-1]))
    elif(world.options.goal == 2):
        lvl_3a_ready = CanReachLocation(locations.CX_REWARD_NAMES[-3])
        lvl_3b_ready = CanReachLocation(locations.CX_REWARD_NAMES[-2])
        lvl_ss_ready = CanReachLocation(locations.CX_REWARD_NAMES[-1])
        world.set_completion_rule(lvl_3a_ready & lvl_3b_ready & lvl_ss_ready)