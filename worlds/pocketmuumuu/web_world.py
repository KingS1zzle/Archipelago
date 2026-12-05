from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

from .options import option_groups, option_presets

class PocketMuuMuuWebWorld(WebWorld):
    game = "Pocket MuuMuu"
    theme = "ocean"
    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up Pocket MuuMuu for MultiWorld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["KingSizzle"],
    )
    tutorials = [setup_en]
    
    option_groups = option_groups
    options_presets = option_presets