from __future__ import annotations

from typing import TYPE_CHECKING, Dict, Optional

from BaseClasses import Location

from . import names, items

if TYPE_CHECKING:
    from .world import PocketMuuMuuWorld

class PMMLocation(Location):
    game = "Pocket MuuMuu"

#ID 161313 = PMM, 2000's are Locations
star_locations: Dict[str, tuple[int, int, int]] = { #Locations for star challenges. (ID, Ram Address, value)
    names.PG1_S1: (1613132001, 0x01091C, 0x01),
    names.PG1_S2: (1613132002, 0x01091C, 0x02),
    names.PG1_S3: (1613132003, 0x01091C, 0x04),

    names.PG2_S1: (1613132011, 0x010944, 0x01),
    names.PG2_S2: (1613132012, 0x010944, 0x02),
    names.PG2_S3: (1613132013, 0x010944, 0x04),

    names.PG3_S1: (1613132021, 0x01096c, 0x01),
    names.PG3_S2: (1613132022, 0x01096c, 0x02),
    names.PG3_S3: (1613132023, 0x01096c, 0x04),

    names.PG4_S1: (1613132031, 0x010994, 0x01),
    names.PG4_S2: (1613132032, 0x010994, 0x02),
    names.PG4_S3: (1613132033, 0x010994, 0x04),

    names.PG5_S1: (1613132041, 0x0109bc, 0x01),
    names.PG5_S2: (1613132042, 0x0109bc, 0x02),
    names.PG5_S3: (1613132043, 0x0109bc, 0x04),

    names.PG6_S1: (1613132051, 0x0109e4, 0x01),
    names.PG6_S2: (1613132052, 0x0109e4, 0x02),
    names.PG6_S3: (1613132053, 0x0109e4, 0x04),

    names.PG7_S1: (1613132061, 0x010a0c, 0x01),
    names.PG7_S2: (1613132062, 0x010a0c, 0x02),
    names.PG7_S3: (1613132063, 0x010a0c, 0x04),

    names.PG8_S1: (1613132071, 0x010a34, 0x01),
    names.PG8_S2: (1613132072, 0x010a34, 0x02),
    names.PG8_S3: (1613132073, 0x010a34, 0x04),

    names.PG9_S1: (1613132081, 0x010a5c, 0x01),
    names.PG9_S2: (1613132082, 0x010a5c, 0x02),
    names.PG9_S3: (1613132083, 0x010a5c, 0x04),

    names.PG10_S1: (1613132091, 0x010a84, 0x01),
    names.PG10_S2: (1613132092, 0x010a84, 0x02),
    names.PG10_S3: (1613132093, 0x010a84, 0x04),

    names.PG11_S1: (1613132101, 0x010aac, 0x01),
    names.PG11_S2: (1613132102, 0x010aac, 0x02),
    names.PG11_S3: (1613132103, 0x010aac, 0x04),

    names.PG12_S1: (1613132111, 0x010ad4, 0x01),
    names.PG12_S2: (1613132112, 0x010ad4, 0x02),
    names.PG12_S3: (1613132113, 0x010ad4, 0x04),

    names.PG13_S1: (1613132121, 0x010afc, 0x01),
    names.PG13_S2: (1613132122, 0x010afc, 0x02),
    names.PG13_S3: (1613132123, 0x010afc, 0x04),

    names.PG14_S1: (1613132131, 0x010b24, 0x01),
    names.PG14_S2: (1613132132, 0x010b24, 0x02),
    names.PG14_S3: (1613132133, 0x010b24, 0x04),

    names.PG15_S1: (1613132141, 0x010b4c, 0x01),
    names.PG15_S2: (1613132142, 0x010b4c, 0x02),
    names.PG15_S3: (1613132143, 0x010b4c, 0x04),

    names.PG16_S1: (1613132151, 0x010b74, 0x01),
    names.PG16_S2: (1613132152, 0x010b74, 0x02),
    names.PG16_S3: (1613132153, 0x010b74, 0x04),

    names.PG17_S1: (1613132161, 0x010b9c, 0x01),
    names.PG17_S2: (1613132162, 0x010b9c, 0x02),
    names.PG17_S3: (1613132163, 0x010b9c, 0x04),

    names.PG18_S1: (1613132171, 0x010bc4, 0x01),
    names.PG18_S2: (1613132172, 0x010bc4, 0x02),
    names.PG18_S3: (1613132173, 0x010bc4, 0x04),

    names.PG19_S1: (1613132181, 0x010bec, 0x01),
    names.PG19_S2: (1613132182, 0x010bec, 0x02),
    names.PG19_S3: (1613132183, 0x010bec, 0x04),

    names.PG20_S1: (1613132191, 0x010c14, 0x01),
    names.PG20_S2: (1613132192, 0x010c14, 0x02),
    names.PG20_S3: (1613132193, 0x010c14, 0x04),

    names.PG21_S1: (1613132201, 0x010c3c, 0x01),
    names.PG21_S2: (1613132202, 0x010c3c, 0x02),
    names.PG21_S3: (1613132203, 0x010c3c, 0x04),

    names.PG22_S1: (1613132211, 0x010c64, 0x01),
    names.PG22_S2: (1613132212, 0x010c64, 0x02),
    names.PG22_S3: (1613132213, 0x010c64, 0x04),

    names.PG23_S1: (1613132221, 0x010c8c, 0x01),
    names.PG23_S2: (1613132222, 0x010c8c, 0x02),
    names.PG23_S3: (1613132223, 0x010c8c, 0x04),

    names.PG24_S1: (1613132231, 0x010cb4, 0x01),
    names.PG24_S2: (1613132232, 0x010cb4, 0x02),
    names.PG24_S3: (1613132233, 0x010cb4, 0x04),

    names.PG25_S1: (1613132241, 0x010cdc, 0x01),
    names.PG25_S2: (1613132242, 0x010cdc, 0x02),
    names.PG25_S3: (1613132243, 0x010cdc, 0x04),

    names.PG26_S1: (1613132251, 0x010d04, 0x01),
    names.PG26_S2: (1613132252, 0x010d04, 0x02),
    names.PG26_S3: (1613132253, 0x010d04, 0x04),
    
    names.PG27_S1: (1613132261, 0x010d2c, 0x01),
    names.PG27_S2: (1613132262, 0x010d2c, 0x02),
    names.PG27_S3: (1613132263, 0x010d2c, 0x04),
    
    names.PG28_S1: (1613132271, 0x010d54, 0x01),
    names.PG28_S2: (1613132272, 0x010d54, 0x02),
    names.PG28_S3: (1613132273, 0x010d54, 0x04),
    
    names.PG29_S1: (1613132281, 0x010d7c, 0x01),
    names.PG29_S2: (1613132282, 0x010d7c, 0x02),
    names.PG29_S3: (1613132283, 0x010d7c, 0x04),
    
    names.PG30_S1: (1613132291, 0x010da4, 0x01),
    names.PG30_S2: (1613132292, 0x010da4, 0x02),
    names.PG30_S3: (1613132293, 0x010da4, 0x04),
    
    names.PG31_S1: (1613132301, 0x010dcc, 0x01),
    names.PG31_S2: (1613132302, 0x010dcc, 0x02),
    names.PG31_S3: (1613132303, 0x010dcc, 0x04),
    
    names.PG32_S1: (1613132311, 0x010df4, 0x01),
    names.PG32_S2: (1613132312, 0x010df4, 0x02),
    names.PG32_S3: (1613132313, 0x010df4, 0x04),
    
    names.PG33_S1: (1613132321, 0x010e1c, 0x01),
    names.PG33_S2: (1613132322, 0x010e1c, 0x02),
    names.PG33_S3: (1613132323, 0x010e1c, 0x04),
    
    names.PG34_S1: (1613132331, 0x010e44, 0x01),
    names.PG34_S2: (1613132332, 0x010e44, 0x02),
    names.PG34_S3: (1613132333, 0x010e44, 0x04),

    names.PG35_S1: (1613132341, 0x010e6c, 0x01),
    names.PG35_S2: (1613132342, 0x010e6c, 0x02),
    names.PG35_S3: (1613132343, 0x010e6c, 0x04),
    
    names.PG36_S1: (1613132351, 0x010e94, 0x01),
    names.PG36_S2: (1613132352, 0x010e94, 0x02),
    names.PG36_S3: (1613132353, 0x010e94, 0x04),
    
    names.PG37_S1: (1613132361, 0x010ebc, 0x01),
    names.PG37_S2: (1613132362, 0x010ebc, 0x02),
    names.PG37_S3: (1613132363, 0x010ebc, 0x04),

    names.PG38_S1: (1613132371, 0x010ee4, 0x01),
    names.PG38_S2: (1613132372, 0x010ee4, 0x02),
    names.PG38_S3: (1613132373, 0x010ee4, 0x04),
    
    names.PG39_S1: (1613132381, 0x010f0c, 0x01),
    names.PG39_S2: (1613132382, 0x010f0c, 0x02),
    names.PG39_S3: (1613132383, 0x010f0c, 0x04),
    
    names.PG40_S1: (1613132391, 0x010f34, 0x01),
    names.PG40_S2: (1613132392, 0x010f34, 0x02),
    names.PG40_S3: (1613132393, 0x010f34, 0x04),
    
    names.PG41_S1: (1613132401, 0x010f5c, 0x01),
    names.PG41_S2: (1613132402, 0x010f5c, 0x02),
    names.PG41_S3: (1613132403, 0x010f5c, 0x04),
    
    names.PG42_S1: (1613132411, 0x010f84, 0x01),
    names.PG42_S2: (1613132412, 0x010f84, 0x02),
    names.PG42_S3: (1613132413, 0x010f84, 0x04),
    
    names.PG43_S1: (1613132421, 0x010fac, 0x01),
    names.PG43_S2: (1613132422, 0x010fac, 0x02),
    names.PG43_S3: (1613132423, 0x010fac, 0x04),
    
    names.PG44_S1: (1613132431, 0x010fd4, 0x01),
    names.PG44_S2: (1613132432, 0x010fd4, 0x02),
    names.PG44_S3: (1613132433, 0x010fd4, 0x04),
    
    names.PG45_S1: (1613132441, 0x010ffc, 0x01),
    names.PG45_S2: (1613132442, 0x010ffc, 0x02),
    names.PG45_S3: (1613132443, 0x010ffc, 0x04),
    
    names.PG46_S1: (1613132451, 0x011024, 0x01),
    names.PG46_S2: (1613132452, 0x011024, 0x02),
    names.PG46_S3: (1613132453, 0x011024, 0x04),
    
    names.PG47_S1: (1613132461, 0x01104c, 0x01),
    names.PG47_S2: (1613132462, 0x01104c, 0x02),
    names.PG47_S3: (1613132463, 0x01104c, 0x04),
    
    names.PG48_S1: (1613132471, 0x011074, 0x01),
    names.PG48_S2: (1613132472, 0x011074, 0x02),
    names.PG48_S3: (1613132473, 0x011074, 0x04),
    
    names.PG49_S1: (1613132481, 0x01109c, 0x01),
    names.PG49_S2: (1613132482, 0x01109c, 0x02),
    names.PG49_S3: (1613132483, 0x01109c, 0x04),
    
    names.PG50_S1: (1613132491, 0x0110c4, 0x01),
    names.PG50_S2: (1613132492, 0x0110c4, 0x02),
    names.PG50_S3: (1613132493, 0x0110c4, 0x04),
    
    names.PG51_S1: (1613132501, 0x0110ec, 0x01),
    names.PG51_S2: (1613132502, 0x0110ec, 0x02),
    names.PG51_S3: (1613132503, 0x0110ec, 0x04),
    
    names.PG52_S1: (1613132511, 0x011114, 0x01),
    names.PG52_S2: (1613132512, 0x011114, 0x02),
    names.PG52_S3: (1613132513, 0x011114, 0x04),
    
    names.PG53_S1: (1613132521, 0x01113c, 0x01),
    names.PG53_S2: (1613132522, 0x01113c, 0x02),
    names.PG53_S3: (1613132523, 0x01113c, 0x04),
    
    names.PG54_S1: (1613132531, 0x011164, 0x01),
    names.PG54_S2: (1613132532, 0x011164, 0x02),
    names.PG54_S3: (1613132533, 0x011164, 0x04),
    
    names.PG55_S1: (1613132541, 0x01118c, 0x01),
    names.PG55_S2: (1613132542, 0x01118c, 0x02),
    names.PG55_S3: (1613132543, 0x01118c, 0x04),
    
    names.PG56_S1: (1613132551, 0x0111b4, 0x01),
    names.PG56_S2: (1613132552, 0x0111b4, 0x02),
    names.PG56_S3: (1613132553, 0x0111b4, 0x04),

    names.PG57_S1: (1613132561, 0x0111dc, 0x01),
    names.PG57_S2: (1613132562, 0x0111dc, 0x02),
    names.PG57_S3: (1613132563, 0x0111dc, 0x04),
    
    names.PG58_S1: (1613132571, 0x011204, 0x01),
    names.PG58_S2: (1613132572, 0x011204, 0x02),
    names.PG58_S3: (1613132573, 0x011204, 0x04),
    
    names.PG59_S1: (1613132581, 0x01122c, 0x01),
    names.PG59_S2: (1613132582, 0x01122c, 0x02),
    names.PG59_S3: (1613132583, 0x01122c, 0x04),
    
    names.PG60_S1: (1613132591, 0x011254, 0x01),
    names.PG60_S2: (1613132592, 0x011254, 0x02),
    names.PG60_S3: (1613132593, 0x011254, 0x04),
    
    names.PG61_S1: (1613132601, 0x01127c, 0x01),
    names.PG61_S2: (1613132602, 0x01127c, 0x02),
    names.PG61_S3: (1613132603, 0x01127c, 0x04),
    
    names.PG62_S1: (1613132611, 0x0112a4, 0x01),
    names.PG62_S2: (1613132612, 0x0112a4, 0x02),
    names.PG62_S3: (1613132613, 0x0112a4, 0x04),
    
    names.PG63_S1: (1613132621, 0x0112cc, 0x01),
    names.PG63_S2: (1613132622, 0x0112cc, 0x02),
    names.PG63_S3: (1613132623, 0x0112cc, 0x04),
    
    names.PG64_S1: (1613132631, 0x0112f4, 0x01),
    names.PG64_S2: (1613132632, 0x0112f4, 0x02),
    names.PG64_S3: (1613132633, 0x0112f4, 0x04),
    
    names.PG65_S1: (1613132641, 0x01131c, 0x01),
    names.PG65_S2: (1613132642, 0x01131c, 0x02),
    names.PG65_S3: (1613132643, 0x01131c, 0x04),
    
    names.PG66_S1: (1613132651, 0x011344, 0x01),
    names.PG66_S2: (1613132652, 0x011344, 0x02),
    names.PG66_S3: (1613132653, 0x011344, 0x04),
    
    names.PG67_S1: (1613132661, 0x01136c, 0x01),
    names.PG67_S2: (1613132662, 0x01136c, 0x02),
    names.PG67_S3: (1613132663, 0x01136c, 0x04),
    
    names.PG68_S1: (1613132671, 0x011394, 0x01),
    names.PG68_S2: (1613132672, 0x011394, 0x02),
    names.PG68_S3: (1613132673, 0x011394, 0x04),
    
    names.PG69_S1: (1613132681, 0x0113bc, 0x01),
    names.PG69_S2: (1613132682, 0x0113bc, 0x02),
    names.PG69_S3: (1613132683, 0x0113bc, 0x04),
    
    names.PG70_S1: (1613132691, 0x0113e4, 0x01),
    names.PG70_S2: (1613132692, 0x0113e4, 0x02),
    names.PG70_S3: (1613132693, 0x0113e4, 0x04),
    
    names.PG71_S1: (1613132701, 0x01140c, 0x01),
    names.PG71_S2: (1613132702, 0x01140c, 0x02),
    names.PG71_S3: (1613132703, 0x01140c, 0x04),
}

fan_unlock_locations: Dict[str, tuple[int, int, int]] = { #PG's that can be bought while the player is Ranked "Game Fan"
    names.PG3_P: (1613132020, 0x01085a, 0x01),
    names.PG4_P: (1613132030, 0x01085b, 0x01),
    names.PG16_P: (1613132150, 0x010867, 0x01),
    names.PG30_P: (1613132290, 0x010875, 0x01),
}

gamer_unlock_locations: Dict[str, tuple[int, int, int]] = { #PG's that can be bought while the player is Ranked "Gamer"
    names.PG19_P: (1613132180, 0x01086a, 0x01),
    names.PG23_P: (1613132220, 0x01086e, 0x01),
    names.PG25_P: (1613132240, 0x010870, 0x01),
    names.PG31_P: (1613132300, 0x010876, 0x01),
    names.PG50_P: (1613132490, 0x010889, 0x01),
    names.PG60_P: (1613132590, 0x010893, 0x01),
}

collector_unlock_locations: Dict[str, tuple[int, int, int]] = { #PG's that can be bought while the player is Ranked "Collector"
    names.PG1_P: (1613132000, 0x010858, 0x01),
    names.PG6_P: (1613132050, 0x01085d, 0x01),
    names.PG12_P: (1613132110, 0x010863, 0x01),
    names.PG20_P: (1613132190, 0x01086b, 0x01),
    names.PG32_P: (1613132310, 0x010877, 0x01),
    names.PG38_P: (1613132370, 0x01087d, 0x01),
    names.PG54_P: (1613132530, 0x01088d, 0x01),
}

rookie_unlock_locations: Dict[str, tuple[int, int, int]] = { #PG's that can be bought while the player is Ranked "Rookie"
    names.PG13_P: (1613132120, 0x010864, 0x01),
    names.PG26_P: (1613132250, 0x010871, 0x01),
    names.PG34_P: (1613132330, 0x010879, 0x01),
    names.PG51_P: (1613132500, 0x01088a, 0x01),
    names.PG52_P: (1613132510, 0x01088b, 0x01),
    names.PG53_P: (1613132520, 0x01088c, 0x01),
    names.PG55_P: (1613132540, 0x01088e, 0x01),
    names.PG62_P: (1613132610, 0x010895, 0x01),
}

player_unlock_locations: Dict[str, tuple[int, int, int]] = { #PG's that can be bought while the player is Ranked "Player"
    names.PG2_P: (1613132010, 0x010859, 0x01),
    names.PG9_P: (1613132080, 0x010860, 0x01),
    names.PG11_P: (1613132100, 0x010862, 0x01),
    names.PG14_P: (1613132130, 0x010865, 0x01),
    names.PG21_P: (1613132200, 0x01086c, 0x01),
    names.PG49_P: (1613132480, 0x010888, 0x01),
    names.PG56_P: (1613132550, 0x01088f, 0x01),
    names.PG58_P: (1613132570, 0x010891, 0x01),
}

pro_unlock_locations: Dict[str, tuple[int, int, int]] = { #PG's that can be bought while the player is Ranked "Game Pro"
    names.PG5_P: (1613132040, 0x01085c, 0x01),
    names.PG15_P: (1613132140, 0x010866, 0x01),
    names.PG29_P: (1613132280, 0x010874, 0x01),
    names.PG35_P: (1613132340, 0x01087a, 0x01),
    names.PG37_P: (1613132360, 0x01087c, 0x01),
    names.PG40_P: (1613132390, 0x01087f, 0x01),
    names.PG46_P: (1613132450, 0x010885, 0x01),
    names.PG64_P: (1613132630, 0x010897, 0x01),
}

ace_unlock_locations: Dict[str, tuple[int, int, int]] = { #PG's that can be bought while the player is Ranked "Ace"
    names.PG8_P: (1613132070, 0x01085f, 0x01),
    names.PG17_P: (1613132160, 0x010868, 0x01),
    names.PG27_P: (1613132260, 0x010872, 0x01),
    names.PG36_P: (1613132350, 0x01087b, 0x01),
    names.PG39_P: (1613132380, 0x01087e, 0x01),
    names.PG44_P: (1613132430, 0x010883, 0x01),
    names.PG48_P: (1613132470, 0x010887, 0x01),
    names.PG70_P: (1613132690, 0x01089d, 0x01),
}

muu24_unlock_locations: Dict[str, tuple[int, int, int]] = { #Store locations that cycle in MuuMuu 24
    #PocketGames
    names.PG10_P: (1613132090, 0x010861, 0x01),
    names.PG22_P: (1613132210, 0x01086d, 0x01),
    names.PG45_P: (1613132440, 0x010884, 0x01),
    names.PG59_P: (1613132580, 0x010892, 0x01),
    names.PG67_P: (1613132660, 0x01089a, 0x01),
    #PocketTools
    names.PT1_P: (1613133000, 0x01083a, 0x01),
    names.PT3_P: (1613133020, 0x01083c, 0x01),
    names.PT4_P: (1613133030, 0x01083d, 0x01),
    names.PT5_P: (1613133040, 0x01083e, 0x01),
    names.PT6_P: (1613133050, 0x01083f, 0x01),
    names.PT7_P: (1613133060, 0x010840, 0x01),
    names.PT8_P: (1613133070, 0x010841, 0x01),
    names.PT10_P: (1613133090, 0x010843, 0x01),
    names.PT11_P: (1613133100, 0x010844, 0x01),
    names.PT12_P: (1613133110, 0x010845, 0x01),
    names.PT13_P: (1613133120, 0x010846, 0x01),
    names.PT14_P: (1613133130, 0x010847, 0x01),
    names.PT15_P: (1613133140, 0x010848, 0x01),
    names.PT19_P: (1613133180, 0x01084c, 0x01),
    names.PT20_P: (1613133190, 0x01084d, 0x01),
    names.PT21_P: (1613133200, 0x01084e, 0x01),
    names.PT24_P: (1613133230, 0x010851, 0x01),
    names.PT26_P: (1613133250, 0x010853, 0x01),
    names.PT27_P: (1613133260, 0x010854, 0x01),
}

construction_unlock_locations: Dict[str, tuple[int, int, int]] = { #Attractions that can be bought in MuuMuu Construction
    names.C1_P: (1613134100, 0x010819, 0x01),
    names.C2_P: (1613134101, 0x01081a, 0x01),
    names.C3_P: (1613134102, 0x01081b, 0x01),
    names.C4_P: (1613134103, 0x01081c, 0x01),
    names.C5_P: (1613134104, 0x01081d, 0x01),
    names.C6_P: (1613134105, 0x01081e, 0x01),
    names.C7_P: (1613134106, 0x01081f, 0x01),
    names.C8_P: (1613134107, 0x010820, 0x01),
    names.C9_P: (1613134108, 0x010821, 0x01),
    names.C10_P: (1613134109, 0x010822, 0x01),
    names.C11_P: (1613134110, 0x010823, 0x01),
    names.C12_P: (1613134111, 0x010824, 0x01),
    names.C13_P: (1613134112, 0x010825, 0x01),
    names.C14_P: (1613134113, 0x010826, 0x01),
    names.C15_P: (1613134114, 0x010827, 0x01),
    names.C16_P: (1613134115, 0x010828, 0x01),
    names.C17_P: (1613134116, 0x010829, 0x01),
    names.C18_P: (1613134117, 0x01082a, 0x01),
}

park_unlock_locations: Dict[str, tuple[int, int, int]] = { #Locations that are unlocked in the MuuMuu Park, either by events or opening boxes
    names.P1_W: (1613135100, 0x010839, 0x01),
    names.P2_P: (1613135101, 0x010833, 0x01),
    names.P3_P: (1613135102, 0x010832, 0x01),
    #PocketGames
    names.PG33_P: (1613132320, 0x010878, 0x01),
    names.PG57_P: (1613132560, 0x010890, 0x01),
    names.PG61_P: (1613132600, 0x010894, 0x01),
    names.PG66_P: (1613132650, 0x010899, 0x01),
    names.PG68_P: (1613132670, 0x01089b, 0x01),
    #PocketTools
    names.PT9_P: (1613133080, 0x010842, 0x01),
    names.PT17_P: (1613133160, 0x01084a, 0x01),
    names.PT28_P: (1613133270, 0x010855, 0x01),
    names.PT29_P: (1613133280, 0x010856, 0x01),
}

lottery_unlock_locations: Dict[str, tuple[int, int, int]] = { #Locations that can be found while buying the 3 item drawing.
    names.L1_P: (1613136100, 0x01082b, 0x01),
    names.L2_P: (1613136101, 0x01082c, 0x01),
    names.L3_P: (1613136102, 0x01082d, 0x01),
    names.L4_P: (1613136103, 0x01082e, 0x01),
    names.L5_P: (1613136104, 0x010830, 0x01),
    names.L6_P: (1613136105, 0x010837, 0x01),
    names.L7_P: (1613136106, 0x010835, 0x01),
    names.L8_P: (1613136107, 0x010834, 0x01),
    names.L9_P: (1613136108, 0x010838, 0x01),
    names.L10_P: (1613136109, 0x010836, 0x01),
    #PocketGames
    names.PG18_P: (1613132170, 0x010869, 0x01),
    names.PG28_P: (1613132270, 0x010873, 0x01),
    names.PG47_P: (1613132460, 0x010886, 0x01),
    names.PG63_P: (1613132620, 0x010896, 0x01),
    names.PG69_P: (1613132680, 0x01089c, 0x01),
    #PocketTools
    names.PT16_P: (1613133150, 0x010849, 0x01),
    names.PT18_P: (1613133170, 0x01084b, 0x01),
    names.PT22_P: (1613133210, 0x01084f, 0x01),
    names.PT23_P: (1613133220, 0x010850, 0x01),
    names.PT30_P: (1613133290, 0x010857, 0x01),
}

black_unlock_locations: Dict[str, tuple[int, int, int]] = { #Locations that can be bought in the secret shop behind the castle.
    names.PG42_P: (1613132410, 0x010881, 0x01),
    names.PG65_P: (1613132640, 0x010898, 0x01),
}

rank_locations: Dict[str, tuple[int, int, int]] = { #Rank up locations from Baron Aloha
    names.D2: (1613137001, 0x010917, 0x01), #5 stars
    names.D3: (1613137002, 0x010917, 0x02), #15 stars
    names.D4: (1613137003, 0x010917, 0x03), #27 stars
    names.D5: (1613137004, 0x010917, 0x04), #41 stars
    names.D6: (1613137005, 0x010917, 0x05), #57 stars
    names.D7: (1613137006, 0x010917, 0x06), #75 stars
    names.D8: (1613137007, 0x010917, 0x07), #95 stars
    names.D9: (1613137008, 0x010917, 0x08), #117 stars
    names.D10: (1613137009, 0x010917, 0x09), #143 stars
    names.D11: (1613137010, 0x010917, 0x0a), #173 stars
    names.D12: (1613137011, 0x010917, 0x0b), #213 stars
}

hint_locations: Dict[str, tuple[int, int, int]] = { #Hint Locations bought from Baron Aloha, one per game.
    names.PG1_H: (1613132004, 0x01091e, 0x01),
    names.PG2_H: (1613132014, 0x010946, 0x01),
    names.PG3_H: (1613132024, 0x01096e, 0x01),
    names.PG4_H: (1613132034, 0x010996, 0x01),
    names.PG5_H: (1613132044, 0x0109be, 0x01),
    names.PG6_H: (1613132054, 0x0109e6, 0x01),
    names.PG7_H: (1613132064, 0x010a0e, 0x01),
    names.PG8_H: (1613132074, 0x010a36, 0x01),
    names.PG9_H: (1613132084, 0x010a5e, 0x01),
    names.PG10_H: (1613132094, 0x010a86, 0x01),
    names.PG11_H: (1613132104, 0x010aae, 0x01),
    names.PG12_H: (1613132114, 0x010ad6, 0x01),
    names.PG13_H: (1613132124, 0x010afe, 0x01),
    names.PG14_H: (1613132134, 0x010b26, 0x01),
    names.PG15_H: (1613132144, 0x010b4e, 0x01),
    names.PG16_H: (1613132154, 0x010b76, 0x01),
    names.PG17_H: (1613132164, 0x010b9e, 0x01),
    names.PG18_H: (1613132174, 0x010bc6, 0x01),
    names.PG19_H: (1613132184, 0x010bee, 0x01),
    names.PG20_H: (1613132194, 0x010c16, 0x01),
    names.PG21_H: (1613132204, 0x010c3e, 0x01),
    names.PG22_H: (1613132214, 0x010c66, 0x01),
    names.PG23_H: (1613132224, 0x010c8e, 0x01),
    names.PG24_H: (1613132234, 0x010cb6, 0x01),
    names.PG25_H: (1613132244, 0x010cde, 0x01),
    names.PG26_H: (1613132254, 0x010d06, 0x01),
    names.PG27_H: (1613132264, 0x010d2e, 0x01),
    names.PG28_H: (1613132274, 0x010d56, 0x01),
    names.PG29_H: (1613132284, 0x010d7e, 0x01),
    names.PG30_H: (1613132294, 0x010da6, 0x01),
    names.PG31_H: (1613132304, 0x010dce, 0x01),
    names.PG32_H: (1613132314, 0x010df6, 0x01),
    names.PG33_H: (1613132324, 0x010e1e, 0x01),
    names.PG34_H: (1613132334, 0x010e46, 0x01),
    names.PG35_H: (1613132344, 0x010e6e, 0x01),
    names.PG36_H: (1613132354, 0x010e96, 0x01),
    names.PG37_H: (1613132364, 0x010ebe, 0x01),
    names.PG38_H: (1613132374, 0x010ee6, 0x01),
    names.PG39_H: (1613132384, 0x010f0e, 0x01),
    names.PG40_H: (1613132394, 0x010f36, 0x01),
    names.PG41_H: (1613132404, 0x010f5e, 0x01),
    names.PG42_H: (1613132414, 0x010f86, 0x01),
    names.PG43_H: (1613132424, 0x010fae, 0x01),
    names.PG44_H: (1613132434, 0x010fd6, 0x01),
    names.PG45_H: (1613132444, 0x010ffe, 0x01),
    names.PG46_H: (1613132454, 0x011026, 0x01),
    names.PG47_H: (1613132464, 0x01104e, 0x01),
    names.PG48_H: (1613132474, 0x011076, 0x01),
    names.PG49_H: (1613132484, 0x01109e, 0x01),
    names.PG50_H: (1613132494, 0x0110c6, 0x01),
    names.PG51_H: (1613132504, 0x0110ee, 0x01),
    names.PG52_H: (1613132514, 0x011116, 0x01),
    names.PG53_H: (1613132524, 0x01113e, 0x01),
    names.PG54_H: (1613132534, 0x011166, 0x01),
    names.PG55_H: (1613132544, 0x01118e, 0x01),
    names.PG56_H: (1613132554, 0x0111b6, 0x01),
    names.PG57_H: (1613132564, 0x0111de, 0x01),
    names.PG58_H: (1613132574, 0x011206, 0x01),
    names.PG59_H: (1613132584, 0x01122e, 0x01),
    names.PG60_H: (1613132594, 0x011256, 0x01),
    names.PG61_H: (1613132604, 0x01127e, 0x01),
    names.PG62_H: (1613132614, 0x0112a6, 0x01),
    names.PG63_H: (1613132624, 0x0112ce, 0x01),
    names.PG64_H: (1613132634, 0x0112f6, 0x01),
    names.PG65_H: (1613132644, 0x01131e, 0x01),
    names.PG66_H: (1613132654, 0x011346, 0x01),
    names.PG67_H: (1613132664, 0x01136e, 0x01),
    names.PG68_H: (1613132674, 0x011396, 0x01),
    names.PG69_H: (1613132684, 0x0113be, 0x01),
    names.PG70_H: (1613132694, 0x0113e6, 0x01),
    names.PG71_H: (1613132704, 0x01140e, 0x01),
}

special_locations: Dict[str, tuple[int, int, int]] = { #Unique locations
    #PocketGames
    names.S1: (1613138001, 0x01086f, 0x01), #This would be the game you didn't pick, given by Baron Aloha after mastering Safe Buster
    names.PG71_P: (1613132700, 0x01089e, 0x01), #Safe Buster is given to you near the end
    names.PG41_P: (1613132400, 0x010880, 0x01), #MuuMuu Counting is given to you during the big sale
    names.PG43_P: (1613132420, 0x010882, 0x01), #Assembly Kiwi is given to you by talking to a special Muu in the Market Island
    #PocketTools
    names.PT2_P: (1613133010, 0x01083b, 0x01), #Random Number Picker is given after waking up the Sleeping MuuMuu
    names.PT25_P: (1613133240, 0x010852, 0x01), #World Watch can only be found at the clock, in MuuMuu Market.
}

def ID(table):
    return {name: data[0] for name, data in table.items()}

location_table = {
    **ID(star_locations),
    **ID(fan_unlock_locations),
    **ID(gamer_unlock_locations),
    **ID(collector_unlock_locations),
    **ID(rookie_unlock_locations),
    **ID(player_unlock_locations),
    **ID(pro_unlock_locations),
    **ID(ace_unlock_locations),
    **ID(muu24_unlock_locations),
    **ID(construction_unlock_locations),
    **ID(park_unlock_locations),
    **ID(lottery_unlock_locations),
    **ID(black_unlock_locations),
    **ID(rank_locations),
    **ID(hint_locations),
    **ID(special_locations),
}

def create_all_locations(world: PocketMuuMuuWorld) -> None:
    islands = world.get_region("Islands")
    islands.add_locations(ID(special_locations), PMMLocation)

    izakaya = world.get_region("Izakaya Island")
    izakaya.add_locations(ID(star_locations), PMMLocation)

    fan = world.get_region("Pocket Fan")
    fan.add_locations(ID(fan_unlock_locations), PMMLocation)

    gamer = world.get_region("Pocket Gamer")
    gamer.add_locations(ID(gamer_unlock_locations), PMMLocation)

    collector = world.get_region("Pocket Collector")
    collector.add_locations(ID(collector_unlock_locations), PMMLocation)

    rookie = world.get_region("Pocket Rookie")
    rookie.add_locations(ID(rookie_unlock_locations), PMMLocation)

    player = world.get_region("Pocket Player")
    player.add_locations(ID(player_unlock_locations), PMMLocation)

    pro = world.get_region("Pocket Game Pro")
    pro.add_locations(ID(pro_unlock_locations), PMMLocation)

    ace = world.get_region("Pocket Ace")
    ace.add_locations(ID(ace_unlock_locations), PMMLocation)

    market = world.get_region("MuuMuu Market")
    market.add_locations(ID(muu24_unlock_locations), PMMLocation)

    construction = world.get_region("MuuMuu Construction")
    construction.add_locations(ID(construction_unlock_locations), PMMLocation)

    lottery = world.get_region("MuuMuu Lottery")
    lottery.add_locations(ID(lottery_unlock_locations), PMMLocation)

    park = world.get_region("MuuMuu Park")
    park.add_locations(ID(park_unlock_locations), PMMLocation)
    
    black = world.get_region("Black Market")
    black.add_locations(ID(black_unlock_locations), PMMLocation)

    dojo = world.get_region("Aloha Dojo")
    dojo.add_locations(ID(rank_locations), PMMLocation)
    dojo.add_locations(ID(hint_locations), PMMLocation)
    
    create_events(world)

def create_events(world: PocketMuuMuuWorld) -> None:
    izakaya = world.get_region("Izakaya Island")
    for star_name in star_locations:
        izakaya.add_event(star_name + " (Event)", "Star", location_type=PMMLocation, item_type=items.PMMItem)

    islands = world.get_region("Islands")
    islands.add_event("Pocket Game Master", "Victory", location_type=PMMLocation, item_type=items.PMMItem)