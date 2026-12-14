from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import items, locations, regions, rules, web_world
from . import options as pmm_options
from .locations import location_table
from .items import item_table

class PocketMuuMuuWorld(World):
    """
    Pocket MuuMuu is a tycoon-like minigame collection with hubworld interactivity.
    Complete checks by playing games, in which earn in-game money to spend on checks to unlock more games.
    """
    game = "Pocket MuuMuu"
    web = web_world.PocketMuuMuuWebWorld()
    
    options_dataclass = pmm_options.PMMOptions
    options: pmm_options.PMMOptions

    location_name_to_id = location_table
    item_name_to_id = item_table

    origin_region_name = "Islands"

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.PMMItem:
        return items.new_item(self, name)

    def get_filler_item_name(self) -> str:
        return items.random_filler_item(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        return self.options.as_dict("goal", "goal_rank", "goal_star_count", "starting_mu", "disable_star_hints")