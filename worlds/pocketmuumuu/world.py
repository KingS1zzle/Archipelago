from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

# Imports of your world's files must be relative.
from . import items, locations, regions, rules, web_world
from . import options as pmm_options

class PocketMuuMuuWorld(World):
    """
    Pocket MuuMuu is a tycoon-like minigame collection with hubworld interactivity.
    Complete checks by playing games, in which earn in-game money to spend on checks to unlock more games.
    """
    game = "Pocket MuuMuu"
    web = web_world.PocketMuuMuuWebWorld()
    
    options_dataclass = pmm_options.PMMOptions
    options: pmm_options.PMMOptions

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = "Islands"

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.APQuestItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    #def fill_slot_data(self) -> Mapping[str, Any]:
    #    return self.options.as_dict(
    #        "hard_mode", "hammer", "extra_starting_chest", "confetti_explosiveness", "player_sprite"
    #    )