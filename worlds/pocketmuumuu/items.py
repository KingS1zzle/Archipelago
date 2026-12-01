from BaseClasses import Item
from typing import NamedTuple, Dict
from . import names


class ItemData(NamedTuple):
    code: int
    progression: bool
    useful: bool = False  # primarily use this for incredibly useful items of their class, like Metal Blade
    skip_balancing: bool = False


class PMMItem(Item):
    game = "Pocket MuuMuu"