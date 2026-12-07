from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

# todo: add option groups

class CT3WebWorld(WebWorld):
    game = "Crazy Taxi 3"

    theme = "partyTime"

    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "How to set up Crazy Taxi 3 for multiworld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["Ham★"]
    )

    tutorials = [setup_en]
