from worlds.AutoWorld import WebWorld

from .options import option_groups, option_presets

class PocketMuuMuuWebWorld(WebWorld):
    game = "Pocket MuuMuu"
    theme = "ocean"
    tutorials = []
    
    option_groups = option_groups
    options_presets = option_presets