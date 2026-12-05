from __future__ import annotations

from typing import TYPE_CHECKING, Dict, Optional

from BaseClasses import ItemClassification, Location

from . import names
from . import items

if TYPE_CHECKING:
    from .world import PocketMuuMuuWorld

class PMMLocation(Location):
    game = "Pocket MuuMuu"

#ID 161313 = PMM
star_locations: Dict[str, Optional[int]] = { #Locations for star challenges
    names.PG1_S1: 1613132011,
    names.PG1_S2: 1613132012,
    names.PG1_S3: 1613132013,

    names.PG2_S1: 1613132021,
    names.PG2_S2: 1613132022,
    names.PG2_S3: 1613132023,

    names.PG3_S1: 1613132031,
    names.PG3_S2: 1613132032,
    names.PG3_S3: 1613132033,

    names.PG4_S1: 1613132041,
    names.PG4_S2: 1613132042,
    names.PG4_S3: 1613132043,

    names.PG5_S1: 1613132051,
    names.PG5_S2: 1613132052,
    names.PG5_S3: 1613132053,

    names.PG6_S1: 1613132061,
    names.PG6_S2: 1613132062,
    names.PG6_S3: 1613132063,

    names.PG7_S1: 1613132071,
    names.PG7_S2: 1613132072,
    names.PG7_S3: 1613132073,

    names.PG8_S1: 1613132081,
    names.PG8_S2: 1613132082,
    names.PG8_S3: 1613132083,

    names.PG9_S1: 1613132091,
    names.PG9_S2: 1613132092,
    names.PG9_S3: 1613132093,

    names.PG10_S1: 1613132101,
    names.PG10_S2: 1613132102,
    names.PG10_S3: 1613132103,

    names.PG11_S1: 1613132111,
    names.PG11_S2: 1613132112,
    names.PG11_S3: 1613132113,

    names.PG12_S1: 1613132121,
    names.PG12_S2: 1613132122,
    names.PG12_S3: 1613132123,

    names.PG13_S1: 1613132131,
    names.PG13_S2: 1613132132,
    names.PG13_S3: 1613132133,

    names.PG14_S1: 1613132141,
    names.PG14_S2: 1613132142,
    names.PG14_S3: 1613132143,

    names.PG15_S1: 1613132151,
    names.PG15_S2: 1613132152,
    names.PG15_S3: 1613132153,

    names.PG16_S1: 1613132161,
    names.PG16_S2: 1613132162,
    names.PG16_S3: 1613132163,

    names.PG17_S1: 1613132171,
    names.PG17_S2: 1613132172,
    names.PG17_S3: 1613132173,

    names.PG18_S1: 1613132181,
    names.PG18_S2: 1613132182,
    names.PG18_S3: 1613132183,

    names.PG19_S1: 1613132191,
    names.PG19_S2: 1613132192,
    names.PG19_S3: 1613132193,

    names.PG20_S1: 1613132201,
    names.PG20_S2: 1613132202,
    names.PG20_S3: 1613132203,

    names.PG21_S1: 1613132211,
    names.PG21_S2: 1613132212,
    names.PG21_S3: 1613132213,

    names.PG22_S1: 1613132221,
    names.PG22_S2: 1613132222,
    names.PG22_S3: 1613132223,

    names.PG23_S1: 1613132231,
    names.PG23_S2: 1613132232,
    names.PG23_S3: 1613132233,

    names.PG24_S1: 1613132241,
    names.PG24_S2: 1613132242,
    names.PG24_S3: 1613132243,

    names.PG25_S1: 1613132251,
    names.PG25_S2: 1613132252,
    names.PG25_S3: 1613132253,

    names.PG26_S1: 1613132261,
    names.PG26_S2: 1613132262,
    names.PG26_S3: 1613132263,
    
    names.PG27_S1: 1613132271,
    names.PG27_S2: 1613132272,
    names.PG27_S3: 1613132273,
    
    names.PG28_S1: 1613132281,
    names.PG28_S2: 1613132282,
    names.PG28_S3: 1613132283,
    
    names.PG29_S1: 1613132291,
    names.PG29_S2: 1613132292,
    names.PG29_S3: 1613132293,
    
    names.PG30_S1: 1613132301,
    names.PG30_S2: 1613132302,
    names.PG30_S3: 1613132303,
    
    names.PG31_S1: 1613132311,
    names.PG31_S2: 1613132312,
    names.PG31_S3: 1613132313,
    
    names.PG32_S1: 1613132321,
    names.PG32_S2: 1613132322,
    names.PG32_S3: 1613132323,
    
    names.PG33_S1: 1613132331,
    names.PG33_S2: 1613132332,
    names.PG33_S3: 1613132333,
    
    names.PG34_S1: 1613132341,
    names.PG34_S2: 1613132342,
    names.PG34_S3: 1613132343,
    
    names.PG35_S1: 1613132351,
    names.PG35_S2: 1613132352,
    names.PG35_S3: 1613132353,
    
    names.PG36_S1: 1613132361,
    names.PG36_S2: 1613132362,
    names.PG36_S3: 1613132363,
    
    names.PG37_S1: 1613132371,
    names.PG37_S2: 1613132372,
    names.PG37_S3: 1613132373,
    
    names.PG38_S1: 1613132381,
    names.PG38_S2: 1613132382,
    names.PG38_S3: 1613132383,
    
    names.PG39_S1: 1613132391,
    names.PG39_S2: 1613132392,
    names.PG39_S3: 1613132393,
    
    names.PG40_S1: 1613132401,
    names.PG40_S2: 1613132402,
    names.PG40_S3: 1613132403,
    
    names.PG41_S1: 1613132411,
    names.PG41_S2: 1613132412,
    names.PG41_S3: 1613132413,
    
    names.PG42_S1: 1613132421,
    names.PG42_S2: 1613132422,
    names.PG42_S3: 1613132423,
    
    names.PG43_S1: 1613132431,
    names.PG43_S2: 1613132432,
    names.PG43_S3: 1613132433,
    
    names.PG44_S1: 1613132441,
    names.PG44_S2: 1613132442,
    names.PG44_S3: 1613132443,
    
    names.PG45_S1: 1613132451,
    names.PG45_S2: 1613132452,
    names.PG45_S3: 1613132453,
    
    names.PG46_S1: 1613132461,
    names.PG46_S2: 1613132462,
    names.PG46_S3: 1613132463,
    
    names.PG47_S1: 1613132471,
    names.PG47_S2: 1613132472,
    names.PG47_S3: 1613132473,
    
    names.PG48_S1: 1613132481,
    names.PG48_S2: 1613132482,
    names.PG48_S3: 1613132483,
    
    names.PG49_S1: 1613132491,
    names.PG49_S2: 1613132492,
    names.PG49_S3: 1613132493,
    
    names.PG50_S1: 1613132501,
    names.PG50_S2: 1613132502,
    names.PG50_S3: 1613132503,
    
    names.PG51_S1: 1613132511,
    names.PG51_S2: 1613132512,
    names.PG51_S3: 1613132513,
    
    names.PG52_S1: 1613132521,
    names.PG52_S2: 1613132522,
    names.PG52_S3: 1613132523,
    
    names.PG53_S1: 1613132531,
    names.PG53_S2: 1613132532,
    names.PG53_S3: 1613132533,
    
    names.PG54_S1: 1613132541,
    names.PG54_S2: 1613132542,
    names.PG54_S3: 1613132543,
    
    names.PG55_S1: 1613132551,
    names.PG55_S2: 1613132552,
    names.PG55_S3: 1613132553,
    
    names.PG56_S1: 1613132561,
    names.PG56_S2: 1613132562,
    names.PG56_S3: 1613132563,
    
    names.PG57_S1: 1613132571,
    names.PG57_S2: 1613132572,
    names.PG57_S3: 1613132573,
    
    names.PG58_S1: 1613132581,
    names.PG58_S2: 1613132582,
    names.PG58_S3: 1613132583,
    
    names.PG59_S1: 1613132591,
    names.PG59_S2: 1613132592,
    names.PG59_S3: 1613132593,
    
    names.PG60_S1: 1613132601,
    names.PG60_S2: 1613132602,
    names.PG60_S3: 1613132603,
    
    names.PG61_S1: 1613132611,
    names.PG61_S2: 1613132612,
    names.PG61_S3: 1613132613,
    
    names.PG62_S1: 1613132621,
    names.PG62_S2: 1613132622,
    names.PG62_S3: 1613132623,
    
    names.PG63_S1: 1613132631,
    names.PG63_S2: 1613132632,
    names.PG63_S3: 1613132633,
    
    names.PG64_S1: 1613132641,
    names.PG64_S2: 1613132642,
    names.PG64_S3: 1613132643,
    
    names.PG65_S1: 1613132651,
    names.PG65_S2: 1613132652,
    names.PG65_S3: 1613132653,
    
    names.PG66_S1: 1613132661,
    names.PG66_S2: 1613132662,
    names.PG66_S3: 1613132663,
    
    names.PG67_S1: 1613132671,
    names.PG67_S2: 1613132672,
    names.PG67_S3: 1613132673,
    
    names.PG68_S1: 1613132681,
    names.PG68_S2: 1613132682,
    names.PG68_S3: 1613132683,
    
    names.PG69_S1: 1613132691,
    names.PG69_S2: 1613132692,
    names.PG69_S3: 1613132693,
    
    names.PG70_S1: 1613132701,
    names.PG70_S2: 1613132702,
    names.PG70_S3: 1613132703,
    
    names.PG71_S1: 1613132711,
    names.PG71_S2: 1613132712,
    names.PG71_S3: 1613132713,
}

fan_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on Fan rank
    names.PG3_P: 1613132030,
    names.PG4_P: 1613132040,
    names.PG16_P: 1613132160,
    names.PG30_P: 1613132300,
}
gamer_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on Gamer rank
    names.PG19_P: 1613132190,
    names.PG23_P: 1613132230,
    names.PG25_P: 1613132250,
    names.PG31_P: 1613132310,
    names.PG50_P: 1613132500,
    names.PG60_P: 1613132600,
}
collector_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on Collector rank
    names.PG1_P: 1613132010,
    names.PG6_P: 1613132060,
    names.PG12_P: 1613132120,
    names.PG20_P: 1613132200,
    names.PG32_P: 1613132320,
    names.PG38_P: 1613132380,
    names.PG54_P: 1613132540,
}
rookie_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on Rookie rank
    names.PG13_P: 1613132130,
    names.PG26_P: 1613132260,
    names.PG34_P: 1613132340,
    names.PG51_P: 1613132510,
    names.PG52_P: 1613132520,
    names.PG53_P: 1613132530,
    names.PG55_P: 1613132550,
    names.PG62_P: 1613132620,
}
player_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on Player rank
    names.PG2_P: 1613132020,
    names.PG9_P: 1613132090,
    names.PG11_P: 1613132110,
    names.PG14_P: 1613132140,
    names.PG21_P: 1613132210,
    names.PG49_P: 1613132490,
    names.PG56_P: 1613132560,
    names.PG58_P: 1613132580,
}
pro_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on Game Pro rank
    names.PG5_P: 1613132050,
    names.PG15_P: 1613132150,
    names.PG29_P: 1613132290,
    names.PG35_P: 1613132350,
    names.PG37_P: 1613132370,
    names.PG40_P: 1613132400,
    names.PG46_P: 1613132460,
    names.PG64_P: 1613132640,
}
ace_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on Ace rank
    names.PG8_P: 1613132080,
    names.PG17_P: 1613132170,
    names.PG27_P: 1613132270,
    names.PG36_P: 1613132360,
    names.PG39_P: 1613132390,
    names.PG44_P: 1613132440,
    names.PG48_P: 1613132480,
    names.PG70_P: 1613132700,
}

muu24_unlock_locations: Dict[str, Optional[int]] = { #Locations based on the 24/7 store.
    #PocketGames
    names.PG10_P: 1613132100,
    names.PG22_P: 1613132220,
    names.PG45_P: 1613132450,
    names.PG59_P: 1613132590,
    names.PG67_P: 1613132670,
    #PocketTools
    names.PT1_P: 1613133010,
    names.PT3_P: 1613133030,
    names.PT4_P: 1613133040,
    names.PT5_P: 1613133050,
    names.PT6_P: 1613133060,
    names.PT7_P: 1613133070,
    names.PT8_P: 1613133080,
    names.PT10_P: 1613133100,
    names.PT11_P: 1613133110,
    names.PT12_P: 1613133120,
    names.PT13_P: 1613133130,
    names.PT14_P: 1613133140,
    names.PT15_P: 1613133150,
    names.PT19_P: 1613133190,
    names.PT20_P: 1613133200,
    names.PT21_P: 1613133210,
    names.PT24_P: 1613133240,
    names.PT26_P: 1613133260,
    names.PT27_P: 1613133270,
}

construction_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on the Construction shop
    names.C1_P: 1613134101,
    names.C2_P: 1613134102,
    names.C3_P: 1613134103,
    names.C4_P: 1613134104,
    names.C5_P: 1613134105,
    names.C6_P: 1613134106,
    names.C7_P: 1613134107,
    names.C8_P: 1613134108,
    names.C9_P: 1613134109,
    names.C10_P: 1613134110,
    names.C11_P: 1613134111,
    names.C12_P: 1613134112,
    names.C13_P: 1613134113,
    names.C14_P: 1613134114,
    names.C15_P: 1613134115,
    names.C16_P: 1613134116,
    names.C17_P: 1613134117,
    names.C18_P: 1613134118,
}

park_unlock_locations: Dict[str, Optional[int]] = { #Locations that are unlocked in the MuuMuu Park
    names.P1_W: 1613135101,
    names.P2_P: 1613135102,
    names.P3_P: 1613135103,
    #PocketGames
    names.PG33_P: 1613132330,
    names.PG57_P: 1613132570,
    names.PG61_P: 1613132610,
    names.PG66_P: 1613132660,
    names.PG68_P: 1613132680,
    #PocketTools
    names.PT9_P: 1613133090,
    names.PT17_P: 1613133170,
    names.PT28_P: 1613133280,
    names.PT29_P: 1613133290,
}

lottery_unlock_locations: Dict[str, Optional[int]] = { #Locations based on Lottery unlocks
    names.L1_P: 1613136101,
    names.L2_P: 1613136102,
    names.L3_P: 1613136103,
    names.L4_P: 1613136104,
    names.L5_P: 1613136105,
    names.L6_P: 1613136106,
    names.L7_P: 1613136107,
    names.L8_P: 1613136108,
    names.L9_P: 1613136109,
    #PocketGames
    names.PG18_P: 1613132180,
    names.PG28_P: 1613132280,
    names.PG47_P: 1613132470,
    names.PG63_P: 1613132630,
    names.PG69_P: 1613132690,
    #PocketTools
    names.PT16_P: 1613133160,
    names.PT18_P: 1613133180,
    names.PT22_P: 1613133220,
    names.PT23_P: 1613133230,
    names.PT30_P: 1613133300,
}

black_unlock_locations: Dict[str, Optional[int]] = { #Locations, based on the Black Market
    names.PG42_P: 1613132420,
    names.PG65_P: 1613132650,
}

rank_locations: Dict[str, Optional[int]] = { #Locations from rank ups from Baron Aloha
    names.D2: 1613137002, #5 stars
    names.D3: 1613137003, #15 stars
    names.D4: 1613137004, #27 stars
    names.D5: 1613137005, #41 stars
    names.D6: 1613137006, #57 stars
    names.D7: 1613137007, #75 stars
    names.D8: 1613137008, #95 stars
    names.D9: 1613137009, #117 stars
    names.D10: 1613137010, #143 stars
    names.D11: 1613137011, #173 stars
    names.D12: 1613137012, #213 stars
}

hint_locations: Dict[str, Optional[int]] = { #Locations based on a hint bought from Baron Aloha, one per game. 
    names.PG1_H: 1613132014,
    names.PG2_H: 1613132024,
    names.PG3_H: 1613132034,
    names.PG4_H: 1613132044,
    names.PG5_H: 1613132054,
    names.PG6_H: 1613132064,
    names.PG7_H: 1613132074,
    names.PG8_H: 1613132084,
    names.PG9_H: 1613132094,
    names.PG10_H: 1613132104,
    names.PG11_H: 1613132114,
    names.PG12_H: 1613132124,
    names.PG13_H: 1613132134,
    names.PG14_H: 1613132144,
    names.PG15_H: 1613132154,
    names.PG16_H: 1613132164,
    names.PG17_H: 1613132174,
    names.PG18_H: 1613132184,
    names.PG19_H: 1613132194,
    names.PG20_H: 1613132204,
    names.PG21_H: 1613132214,
    names.PG22_H: 1613132224,
    names.PG23_H: 1613132234,
    names.PG24_H: 1613132244,
    names.PG25_H: 1613132254,
    names.PG26_H: 1613132264,
    names.PG27_H: 1613132274,
    names.PG28_H: 1613132284,
    names.PG29_H: 1613132294,
    names.PG30_H: 1613132304,
    names.PG31_H: 1613132314,
    names.PG32_H: 1613132324,
    names.PG33_H: 1613132334,
    names.PG34_H: 1613132344,
    names.PG35_H: 1613132354,
    names.PG36_H: 1613132364,
    names.PG37_H: 1613132374,
    names.PG38_H: 1613132384,
    names.PG39_H: 1613132394,
    names.PG40_H: 1613132404,
    names.PG41_H: 1613132414,
    names.PG42_H: 1613132424,
    names.PG43_H: 1613132434,
    names.PG44_H: 1613132444,
    names.PG45_H: 1613132454,
    names.PG46_H: 1613132464,
    names.PG47_H: 1613132474,
    names.PG48_H: 1613132484,
    names.PG49_H: 1613132494,
    names.PG50_H: 1613132504,
    names.PG51_H: 1613132514,
    names.PG52_H: 1613132524,
    names.PG53_H: 1613132534,
    names.PG54_H: 1613132544,
    names.PG55_H: 1613132554,
    names.PG56_H: 1613132564,
    names.PG57_H: 1613132574,
    names.PG58_H: 1613132584,
    names.PG59_H: 1613132594,
    names.PG60_H: 1613132604,
    names.PG61_H: 1613132614,
    names.PG62_H: 1613132624,
    names.PG63_H: 1613132634,
    names.PG64_H: 1613132644,
    names.PG65_H: 1613132654,
    names.PG66_H: 1613132664,
    names.PG67_H: 1613132674,
    names.PG68_H: 1613132684,
    names.PG69_H: 1613132694,
    names.PG70_H: 1613132704,
    names.PG71_H: 1613132714,
}

special_locations: Dict[str, Optional[int]] = { #Unique locations
    #PocketGames
    names.S1: 1613138001, #Quarky and Auto Racing can be unlocked at the start, where you get a choice of one of two starting games
    names.S2: 1613138002, #From Baron Aloha after mastering Safe Buster
    names.PG71_P: 1613132710, #Safe Buster is given to you near the end
    names.PG41_P: 1613132410, #MuuMuu Counting is given to you during the big sale
    names.PG43_P: 1613132430, #Assembly Kiwi is given to you by talking to a special Muu in the Market Island
    #PocketTools
    names.PT2_P: 1613133020, #Random Number Picker is given after waking up the Sleeping MuuMuu
    names.PT25_P: 1613133250, #World Watch can only be found at the clock, in MuuMuu Market.
}

LOCATION_NAME_TO_ID = {
    **star_locations,
    **fan_unlock_locations,
    **gamer_unlock_locations,
    **collector_unlock_locations,
    **rookie_unlock_locations,
    **player_unlock_locations,
    **pro_unlock_locations,
    **ace_unlock_locations,
    **muu24_unlock_locations,
    **construction_unlock_locations,
    **park_unlock_locations,
    **lottery_unlock_locations,
    **black_unlock_locations,
    **rank_locations,
    **hint_locations,
    **special_locations,
}

def create_all_locations(world: PocketMuuMuuWorld) -> None:
    islands = world.get_region("Islands")
    islands.add_locations(special_locations, PMMLocation)

    izakaya = world.get_region("Izakaya Island")
    izakaya.add_locations(star_locations, PMMLocation)

    fan = world.get_region("Pocket Fan")
    fan.add_locations(fan_unlock_locations, PMMLocation)

    gamer = world.get_region("Pocket Gamer")
    gamer.add_locations(gamer_unlock_locations, PMMLocation)

    collector = world.get_region("Pocket Collector")
    collector.add_locations(collector_unlock_locations, PMMLocation)

    rookie = world.get_region("Pocket Rookie")
    rookie.add_locations(rookie_unlock_locations, PMMLocation)

    player = world.get_region("Pocket Player")
    player.add_locations(player_unlock_locations, PMMLocation)

    pro = world.get_region("Pocket Game Pro")
    pro.add_locations(pro_unlock_locations, PMMLocation)

    ace = world.get_region("Pocket Ace")
    ace.add_locations(ace_unlock_locations, PMMLocation)

    market = world.get_region("MuuMuu Market")
    market.add_locations(muu24_unlock_locations, PMMLocation)

    construction = world.get_region("MuuMuu Construction")
    construction.add_locations(construction_unlock_locations, PMMLocation)

    lottery = world.get_region("MuuMuu Lottery")
    lottery.add_locations(lottery_unlock_locations, PMMLocation)

    park = world.get_region("MuuMuu Park")
    park.add_locations(park_unlock_locations, PMMLocation)
    

    black = world.get_region("Black Market")
    black.add_locations(black_unlock_locations, PMMLocation)

    dojo = world.get_region("Aloha Dojo")
    dojo.add_locations(rank_locations, PMMLocation)
    dojo.add_locations(hint_locations, PMMLocation)
    
    create_events(world)

def create_events(world: PocketMuuMuuWorld) -> None:
    izakaya = world.get_region("Izakaya Island")
    for star_name in star_locations:
        izakaya.add_event(star_name + " (Event)", "Star", location_type=PMMLocation, item_type=items.PMMItem)

    islands = world.get_region("Islands")
    islands.add_event("Pocket Game Master", "Victory", location_type=PMMLocation, item_type=items.PMMItem)

    park = world.get_region("MuuMuu Park")
    park.add_event("Sleeping MuuMuu Woken (Event)", "Sleeping MuuMuu Woken", location_type=PMMLocation, item_type=items.PMMItem)