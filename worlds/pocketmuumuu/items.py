from __future__ import annotations

from typing import TYPE_CHECKING, Dict

from BaseClasses import Item, ItemClassification

from . import names
from .options import StartingGamePool

if TYPE_CHECKING:
    from .world import PocketMuuMuuWorld

class PMMItem(Item):
    game = "Pocket MuuMuu"

#ID 161313 = PMM
game_unlock_items: Dict[str, int] = { #PocketGames as items
    names.PG1_U: 1613131010,
    names.PG2_U: 1613131020,
    names.PG3_U: 1613131030,
    names.PG4_U: 1613131040,
    names.PG5_U: 1613131050,
    names.PG6_U: 1613131060,
    names.PG7_U: 1613131070,
    names.PG8_U: 1613131080,
    names.PG9_U: 1613131090,
    names.PG10_U: 1613131100,
    names.PG11_U: 1613131110,
    names.PG12_U: 1613131120,
    names.PG13_U: 1613131130,
    names.PG14_U: 1613131140,
    names.PG15_U: 1613131150,
    names.PG16_U: 1613131160,
    names.PG17_U: 1613131170,
    names.PG18_U: 1613131180,
    names.PG19_U: 1613131190,
    names.PG20_U: 1613131200,
    names.PG21_U: 1613131210,
    names.PG22_U: 1613131220,
    names.PG23_U: 1613131230,
    names.PG24_U: 1613131240,
    names.PG25_U: 1613131250,
    names.PG26_U: 1613131260,
    names.PG27_U: 1613131270,
    names.PG28_U: 1613131280,
    names.PG29_U: 1613131290,
    names.PG30_U: 1613131300,
    names.PG31_U: 1613131310,
    names.PG32_U: 1613131320,
    names.PG33_U: 1613131330,
    names.PG34_U: 1613131340,
    names.PG35_U: 1613131350,
    names.PG36_U: 1613131360,
    names.PG37_U: 1613131370,
    names.PG38_U: 1613131380,
    names.PG39_U: 1613131390,
    names.PG40_U: 1613131400,
    names.PG41_U: 1613131410,
    names.PG42_U: 1613131420,
    names.PG43_U: 1613131430,
    names.PG44_U: 1613131440,
    names.PG45_U: 1613131450,
    names.PG46_U: 1613131460,
    names.PG47_U: 1613131470,
    names.PG48_U: 1613131480,
    names.PG49_U: 1613131490,
    names.PG50_U: 1613131500,
    names.PG51_U: 1613131510,
    names.PG52_U: 1613131520,
    names.PG53_U: 1613131530,
    names.PG54_U: 1613131540,
    names.PG55_U: 1613131550,
    names.PG56_U: 1613131560,
    names.PG57_U: 1613131570,
    names.PG58_U: 1613131580,
    names.PG59_U: 1613131590,
    names.PG60_U: 1613131600,
    names.PG61_U: 1613131610,
    names.PG62_U: 1613131620,
    names.PG63_U: 1613131630,
    names.PG64_U: 1613131640,
    names.PG65_U: 1613131650,
    names.PG66_U: 1613131660,
    names.PG67_U: 1613131670,
    names.PG68_U: 1613131680,
    names.PG69_U: 1613131690,
    names.PG70_U: 1613131700,
    names.PG71_U: 1613131710,
}

tool_unlock_items: Dict[str, int] = { #PocketTools as items
    names.PT1_U: 1613131801,
    names.PT2_U: 1613131802,
    names.PT3_U: 1613131803,
    names.PT4_U: 1613131804,
    names.PT5_U: 1613131805,
    names.PT6_U: 1613131806,
    names.PT7_U: 1613131807,
    names.PT8_U: 1613131808,
    names.PT9_U: 1613131809,
    names.PT10_U: 1613131810,
    names.PT11_U: 1613131811,
    names.PT12_U: 1613131812,
    names.PT13_U: 1613131813,
    names.PT14_U: 1613131814,
    names.PT15_U: 1613131815,
    names.PT16_U: 1613131816,
    names.PT17_U: 1613131817,
    names.PT18_U: 1613131818,
    names.PT19_U: 1613131819,
    names.PT20_U: 1613131820,
    names.PT21_U: 1613131821,
    names.PT22_U: 1613131822,
    names.PT23_U: 1613131823,
    names.PT24_U: 1613131824,
    names.PT25_U: 1613131825,
    names.PT26_U: 1613131826,
    names.PT27_U: 1613131827,
    names.PT28_U: 1613131828,
    names.PT29_U: 1613131829,
    names.PT30_U: 1613131830,
}

construction_items: Dict[str, int] = { #MuuMuu Park attractions as items
    names.C1_U: 1613134001,
    names.C2_U: 1613134002,
    names.C3_U: 1613134003,
    names.C4_U: 1613134004,
    names.C5_U: 1613134005,
    names.C6_U: 1613134006,
    names.C7_U: 1613134007,
    names.C8_U: 1613134008,
    names.C9_U: 1613134009,
    names.C10_U: 1613134010,
    names.C11_U: 1613134011,
    names.C12_U: 1613134012,
    names.C13_U: 1613134013,
    names.C14_U: 1613134014,
    names.C15_U: 1613134015,
    names.C16_U: 1613134016,
    names.C17_U: 1613134017,
    names.C18_U: 1613134018,
}

park_items: Dict[str, int] = { #Upgrades found in the MuuMuu Park boxes
    names.P2_U: 1613135002, #Jump Shoes
    names.P3_U: 1613135003, #Rachel A.I.
}

lottery_items: Dict[str, int] = { #Park unlockables and frames won in the Lottery
    names.L1_U: 1613136001,
    names.L2_U: 1613136002,
    names.L3_U: 1613136003,
    names.L4_U: 1613136004,
    names.L5_U: 1613136005,
    names.L6_U: 1613136006,
    names.L7_U: 1613136007,
    names.L8_U: 1613136008,
    names.L9_U: 1613136009,
}

hint_items: Dict[str, int] = { #PocketGame hints as items
    names.PG1_HU: 1613131014,
    names.PG2_HU: 1613131024,
    names.PG3_HU: 1613131034,
    names.PG4_HU: 1613131044,
    names.PG5_HU: 1613131054,
    names.PG6_HU: 1613131064,
    names.PG7_HU: 1613131074,
    names.PG8_HU: 1613131084,
    names.PG9_HU: 1613131094,
    names.PG10_HU: 1613131104,
    names.PG11_HU: 1613131114,
    names.PG12_HU: 1613131124,
    names.PG13_HU: 1613131134,
    names.PG14_HU: 1613131144,
    names.PG15_HU: 1613131154,
    names.PG16_HU: 1613131164,
    names.PG17_HU: 1613131174,
    names.PG18_HU: 1613131184,
    names.PG19_HU: 1613131194,
    names.PG20_HU: 1613131204,
    names.PG21_HU: 1613131214,
    names.PG22_HU: 1613131224,
    names.PG23_HU: 1613131234,
    names.PG24_HU: 1613131244,
    names.PG25_HU: 1613131254,
    names.PG26_HU: 1613131264,
    names.PG27_HU: 1613131274,
    names.PG28_HU: 1613131284,
    names.PG29_HU: 1613131294,
    names.PG30_HU: 1613131304,
    names.PG31_HU: 1613131314,
    names.PG32_HU: 1613131324,
    names.PG33_HU: 1613131334,
    names.PG34_HU: 1613131344,
    names.PG35_HU: 1613131354,
    names.PG36_HU: 1613131364,
    names.PG37_HU: 1613131374,
    names.PG38_HU: 1613131384,
    names.PG39_HU: 1613131394,
    names.PG40_HU: 1613131404,
    names.PG41_HU: 1613131414,
    names.PG42_HU: 1613131424,
    names.PG43_HU: 1613131434,
    names.PG44_HU: 1613131444,
    names.PG45_HU: 1613131454,
    names.PG46_HU: 1613131464,
    names.PG47_HU: 1613131474,
    names.PG48_HU: 1613131484,
    names.PG49_HU: 1613131494,
    names.PG50_HU: 1613131504,
    names.PG51_HU: 1613131514,
    names.PG52_HU: 1613131524,
    names.PG53_HU: 1613131534,
    names.PG54_HU: 1613131544,
    names.PG55_HU: 1613131554,
    names.PG56_HU: 1613131564,
    names.PG57_HU: 1613131574,
    names.PG58_HU: 1613131584,
    names.PG59_HU: 1613131594,
    names.PG60_HU: 1613131604,
    names.PG61_HU: 1613131614,
    names.PG62_HU: 1613131624,
    names.PG63_HU: 1613131634,
    names.PG64_HU: 1613131644,
    names.PG65_HU: 1613131654,
    names.PG66_HU: 1613131664,
    names.PG67_HU: 1613131674,
    names.PG68_HU: 1613131684,
    names.PG69_HU: 1613131694,
    names.PG70_HU: 1613131704,
    names.PG71_HU: 1613131714,
}

filler_items: Dict[str, int] = { #Money
    names.Mu1: 1613131901,
    names.Mu25: 1613131902,
    names.Mu50: 1613131903,
    names.Mu100: 1613131904,
    names.Mu500: 1613131905,
    names.Mu1000: 1613131906,
    names.Mu2500: 1613131907,
    names.Mu5000: 1613131908,
}

useful_items: Dict[str, int] = { #Time changes
    names.T1: 1613131911,
    names.T2: 1613131912,
    names.T3: 1613131913,
    names.T4: 1613131914,
}

trap_items: Dict[str, int] = { #Traps
    names.Tax5: 1613131921,
    names.Tax15: 1613131922,
    names.Tax25: 1613131923,
    names.FrameSwap: 1613131924,
}

fan_games = [names.PG3_U, names.PG4_U, names.PG16_U, names.PG30_U]
gamer_games = [names.PG19_U, names.PG23_U, names.PG25_U, names.PG31_U, names.PG50_U, names.PG60_U]
collector_games = [names.PG1_U, names.PG6_U, names.PG12_U, names.PG20_U, names.PG32_U, names.PG38_U, names.PG54_U]
rookie_games = [names.PG13_U, names.PG26_U, names.PG34_U, names.PG51_U, names.PG52_U, names.PG53_U, names.PG55_U, names.PG62_U]
player_games = [names.PG2_U, names.PG9_U, names.PG11_U, names.PG14_U, names.PG21_U, names.PG49_U, names.PG56_U, names.PG58_U]
pro_games = [names.PG5_U, names.PG15_U, names.PG29_U, names.PG35_U, names.PG37_U, names.PG40_U, names.PG46_U, names.PG64_U]
ace_games = [names.PG8_U, names.PG17_U, names.PG27_U, names.PG36_U, names.PG39_U, names.PG44_U, names.PG48_U, names.PG70_U]

ITEM_NAME_TO_ID = {
    **game_unlock_items,
    **tool_unlock_items,
    **construction_items,
    **park_items,
    **lottery_items,
    **hint_items,
    **filler_items,
    **useful_items,
    **trap_items,
}

# Attractions that the rules.py logic needs (Castle/cannon, Coaster, Propeller 1, Scaffold 1, Scaffold 3, Hero of the South Sea, Whale)
progression_construction = {
    names.C1_U,
    names.C4_U,
    names.C7_U,
    names.C11_U,
    names.C13_U,
    names.C17_U,
    names.C18_U,
}

def get_item_classification(name: str) -> ItemClassification:
    #PocketGames & PocketTools. Attractions and Jump Shoes needed for the Sleeping Muu, Jump Shoes box, and Rachel
    if name in game_unlock_items or name in tool_unlock_items or name in progression_construction or name == names.P2_U:
        return ItemClassification.progression
    if name == names.P3_U or name in lottery_items or name in filler_items:
        return ItemClassification.filler
    if name in trap_items:
        return ItemClassification.trap
    return ItemClassification.useful

def get_random_filler_item_name(world: PocketMuuMuuWorld) -> str:
    if world.random.randint(0, 99) < world.options.trap_chance:
        weights = [world.options.tax5_weight.value, world.options.tax15_weight.value,
                   world.options.tax25_weight.value, world.options.frame_swap_weight.value]
        if sum(weights) > 0: #Only pick a trap if at least one trap is turned on
            return world.random.choices([names.Tax5, names.Tax15, names.Tax25, names.FrameSwap], weights=weights)[0]
    return world.random.choice(list(filler_items))

def create_item_with_correct_classification(world: PocketMuuMuuWorld, name: str) -> PMMItem:

    classification = get_item_classification(name)

    return PMMItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: PocketMuuMuuWorld) -> None:
    itempool: list[Item] = []

    pool_choice = world.options.starting_game_pool.value
    if pool_choice == StartingGamePool.option_quarky:
        starting_pool = [names.PG7_U]
    elif pool_choice == StartingGamePool.option_auto_racing:
        starting_pool = [names.PG24_U]
    elif pool_choice == StartingGamePool.option_full_random:
        starting_pool = list(game_unlock_items) + list(tool_unlock_items)
    else:
        starting_pool = [names.PG7_U, names.PG24_U]
        if pool_choice >= StartingGamePool.option_vanilla_to_fan:
            starting_pool += fan_games
        if pool_choice >= StartingGamePool.option_vanilla_to_gamer:
            starting_pool += gamer_games
        if pool_choice >= StartingGamePool.option_vanilla_to_collector:
            starting_pool += collector_games
        if pool_choice >= StartingGamePool.option_vanilla_to_rookie:
            starting_pool += rookie_games
        if pool_choice >= StartingGamePool.option_vanilla_to_player:
            starting_pool += player_games
        if pool_choice >= StartingGamePool.option_vanilla_to_pro:
            starting_pool += pro_games
        if pool_choice >= StartingGamePool.option_vanilla_to_ace:
            starting_pool += ace_games

    starting_game = world.random.choice(starting_pool)
    world.push_precollected(world.create_item(starting_game))

    for name in game_unlock_items:
        if name != starting_game:
            itempool.append(world.create_item(name))
    for name in hint_items:
        itempool.append(world.create_item(name))
    for name in tool_unlock_items:
        if name != starting_game:
            itempool.append(world.create_item(name))
    for name in construction_items:
        itempool.append(world.create_item(name))
    for name in park_items:
        itempool.append(world.create_item(name))
    for name in lottery_items:
        itempool.append(world.create_item(name))
    for name in useful_items:
        itempool.append(world.create_item(name))

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    world.multiworld.itempool += itempool