from __future__ import annotations

from typing import TYPE_CHECKING, Dict

from BaseClasses import Item, ItemClassification

from . import names
from .options import StartingGamePool

if TYPE_CHECKING:
    from .world import PocketMuuMuuWorld

class PMMItem(Item):
    game = "Pocket MuuMuu"

#ID 161313 = PMM, 1000's are Items
game_unlock_items: Dict[str, tuple[int, int, int]] = { #PocketGames as items. (ID, Ram Address, value)
    names.PG1_U: (1613131000, 0x010858, 0x01),
    names.PG2_U: (1613131010, 0x010859, 0x01),
    names.PG3_U: (1613131020, 0x01085a, 0x01),
    names.PG4_U: (1613131030, 0x01085b, 0x01),
    names.PG5_U: (1613131040, 0x01085c, 0x01),
    names.PG6_U: (1613131050, 0x01085d, 0x01),
    names.PG7_U: (1613131060, 0x01085e, 0x01),
    names.PG8_U: (1613131070, 0x01085f, 0x01),
    names.PG9_U: (1613131080, 0x010860, 0x01),
    names.PG10_U: (1613131090, 0x010861, 0x01),
    names.PG11_U: (1613131100, 0x010862, 0x01),
    names.PG12_U: (1613131110, 0x010863, 0x01),
    names.PG13_U: (1613131120, 0x010864, 0x01),
    names.PG14_U: (1613131130, 0x010865, 0x01),
    names.PG15_U: (1613131140, 0x010866, 0x01),
    names.PG16_U: (1613131150, 0x010867, 0x01),
    names.PG17_U: (1613131160, 0x010868, 0x01),
    names.PG18_U: (1613131170, 0x010869, 0x01),
    names.PG19_U: (1613131180, 0x01086a, 0x01),
    names.PG20_U: (1613131190, 0x01086b, 0x01),
    names.PG21_U: (1613131200, 0x01086c, 0x01),
    names.PG22_U: (1613131210, 0x01086d, 0x01),
    names.PG23_U: (1613131220, 0x01086e, 0x01),
    names.PG24_U: (1613131230, 0x01086f, 0x01),
    names.PG25_U: (1613131240, 0x010870, 0x01),
    names.PG26_U: (1613131250, 0x010871, 0x01),
    names.PG27_U: (1613131260, 0x010872, 0x01),
    names.PG28_U: (1613131270, 0x010873, 0x01),
    names.PG29_U: (1613131280, 0x010874, 0x01),
    names.PG30_U: (1613131290, 0x010875, 0x01),
    names.PG31_U: (1613131300, 0x010876, 0x01),
    names.PG32_U: (1613131310, 0x010877, 0x01),
    names.PG33_U: (1613131320, 0x010878, 0x01),
    names.PG34_U: (1613131330, 0x010879, 0x01),
    names.PG35_U: (1613131340, 0x01087a, 0x01),
    names.PG36_U: (1613131350, 0x01087b, 0x01),
    names.PG37_U: (1613131360, 0x01087c, 0x01),
    names.PG38_U: (1613131370, 0x01087d, 0x01),
    names.PG39_U: (1613131380, 0x01087e, 0x01),
    names.PG40_U: (1613131390, 0x01087f, 0x01),
    names.PG41_U: (1613131400, 0x010880, 0x01),
    names.PG42_U: (1613131410, 0x010881, 0x01),
    names.PG43_U: (1613131420, 0x010882, 0x01),
    names.PG44_U: (1613131430, 0x010883, 0x01),
    names.PG45_U: (1613131440, 0x010884, 0x01),
    names.PG46_U: (1613131450, 0x010885, 0x01),
    names.PG47_U: (1613131460, 0x010886, 0x01),
    names.PG48_U: (1613131470, 0x010887, 0x01),
    names.PG49_U: (1613131480, 0x010888, 0x01),
    names.PG50_U: (1613131490, 0x010889, 0x01),
    names.PG51_U: (1613131500, 0x01088a, 0x01),
    names.PG52_U: (1613131510, 0x01088b, 0x01),
    names.PG53_U: (1613131520, 0x01088c, 0x01),
    names.PG54_U: (1613131530, 0x01088d, 0x01),
    names.PG55_U: (1613131540, 0x01088e, 0x01),
    names.PG56_U: (1613131550, 0x01088f, 0x01),
    names.PG57_U: (1613131560, 0x010890, 0x01),
    names.PG58_U: (1613131570, 0x010891, 0x01),
    names.PG59_U: (1613131580, 0x010892, 0x01),
    names.PG60_U: (1613131590, 0x010893, 0x01),
    names.PG61_U: (1613131600, 0x010894, 0x01),
    names.PG62_U: (1613131610, 0x010895, 0x01),
    names.PG63_U: (1613131620, 0x010896, 0x01),
    names.PG64_U: (1613131630, 0x010897, 0x01),
    names.PG65_U: (1613131640, 0x010898, 0x01),
    names.PG66_U: (1613131650, 0x010899, 0x01),
    names.PG67_U: (1613131660, 0x01089a, 0x01),
    names.PG68_U: (1613131670, 0x01089b, 0x01),
    names.PG69_U: (1613131680, 0x01089c, 0x01),
    names.PG70_U: (1613131690, 0x01089d, 0x01),
    names.PG71_U: (1613131700, 0x01089e, 0x01),
}

tool_unlock_items: Dict[str, tuple[int, int, int]] = { #PocketTools as items
    names.PT1_U: (1613131800, 0x01083a, 0x01),
    names.PT2_U: (1613131801, 0x01083b, 0x01),
    names.PT3_U: (1613131802, 0x01083c, 0x01),
    names.PT4_U: (1613131803, 0x01083d, 0x01),
    names.PT5_U: (1613131804, 0x01083e, 0x01),
    names.PT6_U: (1613131805, 0x01083f, 0x01),
    names.PT7_U: (1613131806, 0x010840, 0x01),
    names.PT8_U: (1613131807, 0x010841, 0x01),
    names.PT9_U: (1613131808, 0x010842, 0x01),
    names.PT10_U: (1613131809, 0x010843, 0x01),
    names.PT11_U: (1613131810, 0x010844, 0x01),
    names.PT12_U: (1613131811, 0x010845, 0x01),
    names.PT13_U: (1613131812, 0x010846, 0x01),
    names.PT14_U: (1613131813, 0x010847, 0x01),
    names.PT15_U: (1613131814, 0x010848, 0x01),
    names.PT16_U: (1613131815, 0x010849, 0x01),
    names.PT17_U: (1613131816, 0x01084a, 0x01),
    names.PT18_U: (1613131817, 0x01084b, 0x01),
    names.PT19_U: (1613131818, 0x01084c, 0x01),
    names.PT20_U: (1613131819, 0x01084d, 0x01),
    names.PT21_U: (1613131820, 0x01084e, 0x01),
    names.PT22_U: (1613131821, 0x01084f, 0x01),
    names.PT23_U: (1613131822, 0x010850, 0x01),
    names.PT24_U: (1613131823, 0x010851, 0x01),
    names.PT25_U: (1613131824, 0x010852, 0x01),
    names.PT26_U: (1613131825, 0x010853, 0x01),
    names.PT27_U: (1613131826, 0x010854, 0x01),
    names.PT28_U: (1613131827, 0x010855, 0x01),
    names.PT29_U: (1613131828, 0x010856, 0x01),
    names.PT30_U: (1613131829, 0x010857, 0x01),
}

construction_items: Dict[str, tuple[int, int, int]] = { #MuuMuu Park attractions as items
    names.C1_U: (1613134000, 0x010819, 0x01),
    names.C2_U: (1613134001, 0x01081a, 0x01),
    names.C3_U: (1613134002, 0x01081b, 0x01),
    names.C4_U: (1613134003, 0x01081c, 0x01),
    names.C5_U: (1613134004, 0x01081d, 0x01),
    names.C6_U: (1613134005, 0x01081e, 0x01),
    names.C7_U: (1613134006, 0x01081f, 0x01),
    names.C8_U: (1613134007, 0x010820, 0x01),
    names.C9_U: (1613134008, 0x010821, 0x01),
    names.C10_U: (1613134009, 0x010822, 0x01),
    names.C11_U: (1613134010, 0x010823, 0x01),
    names.C12_U: (1613134011, 0x010824, 0x01),
    names.C13_U: (1613134012, 0x010825, 0x01),
    names.C14_U: (1613134013, 0x010826, 0x01),
    names.C15_U: (1613134014, 0x010827, 0x01),
    names.C16_U: (1613134015, 0x010828, 0x01),
    names.C17_U: (1613134016, 0x010829, 0x01),
    names.C18_U: (1613134017, 0x01082a, 0x01),
}

park_items: Dict[str, tuple[int, int, int]] = { #Upgrades found in the MuuMuu Park
    names.L_U: (1613135000, 0x010839, 0x01),
    names.P2_U: (1613135001, 0x010833, 0x01),
    names.P3_U: (1613135002, 0x010832, 0x01),
}

lottery_items: Dict[str, tuple[int, int, int]] = { #Park unlockables and frames won in the Lottery
    names.L1_U: (1613136000, 0x01082b, 0x01),
    names.L2_U: (1613136001, 0x01082c, 0x01),
    names.L3_U: (1613136002, 0x01082d, 0x01),
    names.L4_U: (1613136003, 0x01082e, 0x01),
    names.L5_U: (1613136004, 0x010830, 0x01),
    names.L6_U: (1613136005, 0x010837, 0x01),
    names.L7_U: (1613136006, 0x010835, 0x01),
    names.L8_U: (1613136007, 0x010834, 0x01),
    names.L9_U: (1613136008, 0x010838, 0x01),
    names.L10_U: (1613136009, 0x010836, 0x01),
}

hint_items: Dict[str, tuple[int, int, int]] = { #PocketGame hints as items
    names.PG1_HU: (1613131004, 0x01091e, 0x01),
    names.PG2_HU: (1613131014, 0x010946, 0x01),
    names.PG3_HU: (1613131024, 0x01096e, 0x01),
    names.PG4_HU: (1613131034, 0x010996, 0x01),
    names.PG5_HU: (1613131044, 0x0109be, 0x01),
    names.PG6_HU: (1613131054, 0x0109e6, 0x01),
    names.PG7_HU: (1613131064, 0x010a0e, 0x01),
    names.PG8_HU: (1613131074, 0x010a36, 0x01),
    names.PG9_HU: (1613131084, 0x010a5e, 0x01),
    names.PG10_HU: (1613131094, 0x010a86, 0x01),
    names.PG11_HU: (1613131104, 0x010aae, 0x01),
    names.PG12_HU: (1613131114, 0x010ad6, 0x01),
    names.PG13_HU: (1613131124, 0x010afe, 0x01),
    names.PG14_HU: (1613131134, 0x010b26, 0x01),
    names.PG15_HU: (1613131144, 0x010b4e, 0x01),
    names.PG16_HU: (1613131154, 0x010b76, 0x01),
    names.PG17_HU: (1613131164, 0x010b9e, 0x01),
    names.PG18_HU: (1613131174, 0x010bc6, 0x01),
    names.PG19_HU: (1613131184, 0x010bee, 0x01),
    names.PG20_HU: (1613131194, 0x010c16, 0x01),
    names.PG21_HU: (1613131204, 0x010c3e, 0x01),
    names.PG22_HU: (1613131214, 0x010c66, 0x01),
    names.PG23_HU: (1613131224, 0x010c8e, 0x01),
    names.PG24_HU: (1613131234, 0x010cb6, 0x01),
    names.PG25_HU: (1613131244, 0x010cde, 0x01),
    names.PG26_HU: (1613131254, 0x010d06, 0x01),
    names.PG27_HU: (1613131264, 0x010d2e, 0x01),
    names.PG28_HU: (1613131274, 0x010d56, 0x01),
    names.PG29_HU: (1613131284, 0x010d7e, 0x01),
    names.PG30_HU: (1613131294, 0x010da6, 0x01),
    names.PG31_HU: (1613131304, 0x010dce, 0x01),
    names.PG32_HU: (1613131314, 0x010df6, 0x01),
    names.PG33_HU: (1613131324, 0x010e1e, 0x01),
    names.PG34_HU: (1613131334, 0x010e46, 0x01),
    names.PG35_HU: (1613131344, 0x010e6e, 0x01),
    names.PG36_HU: (1613131354, 0x010e96, 0x01),
    names.PG37_HU: (1613131364, 0x010ebe, 0x01),
    names.PG38_HU: (1613131374, 0x010ee6, 0x01),
    names.PG39_HU: (1613131384, 0x010f0e, 0x01),
    names.PG40_HU: (1613131394, 0x010f36, 0x01),
    names.PG41_HU: (1613131404, 0x010f5e, 0x01),
    names.PG42_HU: (1613131414, 0x010f86, 0x01),
    names.PG43_HU: (1613131424, 0x010fae, 0x01),
    names.PG44_HU: (1613131434, 0x010fd6, 0x01),
    names.PG45_HU: (1613131444, 0x010ffe, 0x01),
    names.PG46_HU: (1613131454, 0x011026, 0x01),
    names.PG47_HU: (1613131464, 0x01104e, 0x01),
    names.PG48_HU: (1613131474, 0x011076, 0x01),
    names.PG49_HU: (1613131484, 0x01109e, 0x01),
    names.PG50_HU: (1613131494, 0x0110c6, 0x01),
    names.PG51_HU: (1613131504, 0x0110ee, 0x01),
    names.PG52_HU: (1613131514, 0x011116, 0x01),
    names.PG53_HU: (1613131524, 0x01113e, 0x01),
    names.PG54_HU: (1613131534, 0x011166, 0x01),
    names.PG55_HU: (1613131544, 0x01118e, 0x01),
    names.PG56_HU: (1613131554, 0x0111b6, 0x01),
    names.PG57_HU: (1613131564, 0x0111de, 0x01),
    names.PG58_HU: (1613131574, 0x011206, 0x01),
    names.PG59_HU: (1613131584, 0x01122e, 0x01),
    names.PG60_HU: (1613131594, 0x011256, 0x01),
    names.PG61_HU: (1613131604, 0x01127e, 0x01),
    names.PG62_HU: (1613131614, 0x0112a6, 0x01),
    names.PG63_HU: (1613131624, 0x0112ce, 0x01),
    names.PG64_HU: (1613131634, 0x0112f6, 0x01),
    names.PG65_HU: (1613131644, 0x01131e, 0x01),
    names.PG66_HU: (1613131654, 0x011346, 0x01),
    names.PG67_HU: (1613131664, 0x01136e, 0x01),
    names.PG68_HU: (1613131674, 0x011396, 0x01),
    names.PG69_HU: (1613131684, 0x0113be, 0x01),
    names.PG70_HU: (1613131694, 0x0113e6, 0x01),
    names.PG71_HU: (1613131704, 0x01140e, 0x01),
}

filler_items: Dict[str, int] = { #Money
    names.MU1: 1613131901,
    names.MU25: 1613131902,
    names.MU50: 1613131903,
    names.MU100: 1613131904,
    names.MU500: 1613131905,
    names.MU1000: 1613131906,
    names.MU2500: 1613131907,
    names.MU5000: 1613131908,
}

useful_items: Dict[str, int] = {
}

trap_items: Dict[str, int] = { #Traps
    names.TAX5: 1613131921,
    names.TAX15: 1613131922,
    names.TAX25: 1613131923,
    names.T1: 1613131911,
    names.T2: 1613131912,
    names.T3: 1613131913,
    names.T4: 1613131914,
    names.FS: 1613131924,
}

fan_games = [names.PG3_U, names.PG4_U, names.PG16_U, names.PG30_U]
gamer_games = [names.PG19_U, names.PG23_U, names.PG25_U, names.PG31_U, names.PG50_U, names.PG60_U]
collector_games = [names.PG1_U, names.PG6_U, names.PG12_U, names.PG20_U, names.PG32_U, names.PG38_U, names.PG54_U]
rookie_games = [names.PG13_U, names.PG26_U, names.PG34_U, names.PG51_U, names.PG52_U, names.PG53_U, names.PG55_U, names.PG62_U]
player_games = [names.PG2_U, names.PG9_U, names.PG11_U, names.PG14_U, names.PG21_U, names.PG49_U, names.PG56_U, names.PG58_U]
pro_games = [names.PG5_U, names.PG15_U, names.PG29_U, names.PG35_U, names.PG37_U, names.PG40_U, names.PG46_U, names.PG64_U]
ace_games = [names.PG8_U, names.PG17_U, names.PG27_U, names.PG36_U, names.PG39_U, names.PG44_U, names.PG48_U, names.PG70_U]
progression_construction = [ names.C1_U, names.C4_U, names.C7_U, names.C11_U, names.C13_U, names.C17_U, names.C18_U,]

def ID(table):
    return {name: data[0] for name, data in table.items()}

item_table = {
    **ID(game_unlock_items),
    **ID(tool_unlock_items),
    **ID(construction_items),
    **ID(park_items),
    **ID(lottery_items),
    **ID(hint_items),
    **filler_items,
    **useful_items,
    **trap_items,
}

def item_classification(name: str) -> ItemClassification: #Categorizing each section based on Progression/Filler/Trap/Useful
    if name in tool_unlock_items:
        return ItemClassification.progression_skip_balancing
    if name in game_unlock_items or name in progression_construction or name == names.L_U:
        return ItemClassification.progression
    if name == names.P3_U or name in lottery_items or name in filler_items:
        return ItemClassification.filler
    if name in trap_items:
        return ItemClassification.trap
    return ItemClassification.useful

def random_filler_item(world: PocketMuuMuuWorld) -> str:
    if world.random.randint(0, 99) < world.options.trap_chance:
        trap_weights = [world.options.tax5_weight.value, world.options.tax15_weight.value, world.options.tax25_weight.value, 
                        world.options.morning_weight.value, world.options.day_weight.value, world.options.evening_weight.value,
                        world.options.night_weight.value, world.options.frame_swap_weight.value]
        if sum(trap_weights) > 0: #If traps are off, gives fillers instead
            return world.random.choices([names.TAX5, names.TAX15, names.TAX25, names.T1, names.T2, names.T3, names.T4, names.FS], weights=trap_weights)[0]
    return world.random.choice(list(filler_items))

def new_item(world: PocketMuuMuuWorld, name: str) -> PMMItem:
    classification = item_classification(name)
    return PMMItem(name, classification, item_table[name], world.player)

def create_all_items(world: PocketMuuMuuWorld) -> None:
    itempool: list[Item] = []

    #Create the starting PocketStation item
    starting_choice = world.options.starting_game_pool.value
    if starting_choice == StartingGamePool.option_quarky:
        starting_pool = [names.PG7_U]
    elif starting_choice == StartingGamePool.option_auto_racing:
        starting_pool = [names.PG24_U]
    elif starting_choice == StartingGamePool.option_full_random:
        starting_pool = list(game_unlock_items) + list(tool_unlock_items)
    else:
        starting_pool = [names.PG7_U, names.PG24_U]
        if starting_choice >= StartingGamePool.option_vanilla_to_fan:
            starting_pool += fan_games
        if starting_choice >= StartingGamePool.option_vanilla_to_gamer:
            starting_pool += gamer_games
        if starting_choice >= StartingGamePool.option_vanilla_to_collector:
            starting_pool += collector_games
        if starting_choice >= StartingGamePool.option_vanilla_to_rookie:
            starting_pool += rookie_games
        if starting_choice >= StartingGamePool.option_vanilla_to_player:
            starting_pool += player_games
        if starting_choice >= StartingGamePool.option_vanilla_to_pro:
            starting_pool += pro_games
        if starting_choice >= StartingGamePool.option_vanilla_to_ace:
            starting_pool += ace_games

    starting_game = world.random.choice(starting_pool)
    world.multiworld.push_precollected(world.create_item(starting_game))
    world.get_location(names.P2_P).place_locked_item(world.create_item(names.P2_U)) #Jump Shoes stay in their box
    world.get_location(names.P3_P).place_locked_item(world.create_item(names.P3_U)) #Rachel A.I. stays in her box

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
        if name != names.P2_U and name != names.P3_U: #Jump Shoes and Rachel A.I. are locked in their boxes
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