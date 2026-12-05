from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import Has, HasAll, HasFromListUnique

from . import names
from .options import Goal

if TYPE_CHECKING:
    from .world import PocketMuuMuuWorld

can_reach_sleepingmuu = Has(names.C11_U) | Has(names.P2_U)
can_reach_jumpshoes = Has(names.C18_U) & (Has(names.P2_U) | (Has(names.C13_U) & (Has(names.C7_U) | Has(names.C4_U))))
can_reach_rachel = Has(names.C17_U) & Has(names.C1_U)

all_pocket_games = [
    names.PG1_U, names.PG2_U, names.PG3_U, names.PG4_U, names.PG5_U, names.PG6_U,
    names.PG7_U, names.PG8_U, names.PG9_U, names.PG10_U, names.PG11_U, names.PG12_U,
    names.PG13_U, names.PG14_U, names.PG15_U, names.PG16_U, names.PG17_U, names.PG18_U,
    names.PG19_U, names.PG20_U, names.PG21_U, names.PG22_U, names.PG23_U, names.PG24_U,
    names.PG25_U, names.PG26_U, names.PG27_U, names.PG28_U, names.PG29_U, names.PG30_U,
    names.PG31_U, names.PG32_U, names.PG33_U, names.PG34_U, names.PG35_U, names.PG36_U,
    names.PG37_U, names.PG38_U, names.PG39_U, names.PG40_U, names.PG41_U, names.PG42_U,
    names.PG43_U, names.PG44_U, names.PG45_U, names.PG46_U, names.PG47_U, names.PG48_U,
    names.PG49_U, names.PG50_U, names.PG51_U, names.PG52_U, names.PG53_U, names.PG54_U,
    names.PG55_U, names.PG56_U, names.PG57_U, names.PG58_U, names.PG59_U, names.PG60_U,
    names.PG61_U, names.PG62_U, names.PG63_U, names.PG64_U, names.PG65_U, names.PG66_U,
    names.PG67_U, names.PG68_U, names.PG69_U, names.PG70_U, names.PG71_U,
]

all_pocket_tools = [
    names.PT1_U, names.PT2_U, names.PT3_U, names.PT4_U, names.PT5_U, names.PT6_U,
    names.PT7_U, names.PT8_U, names.PT9_U, names.PT10_U, names.PT11_U, names.PT12_U,
    names.PT13_U, names.PT14_U, names.PT15_U, names.PT16_U, names.PT17_U, names.PT18_U,
    names.PT19_U, names.PT20_U, names.PT21_U, names.PT22_U, names.PT23_U, names.PT24_U,
    names.PT25_U, names.PT26_U, names.PT27_U, names.PT28_U, names.PT29_U, names.PT30_U,
]

goal_rank_stars = [5, 15, 27, 41, 57, 75, 95, 117, 143, 173, 213]

def set_all_rules(world: PocketMuuMuuWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: PocketMuuMuuWorld) -> None:
    fan_to_gamer = world.get_entrance("Pocket Fan to Pocket Gamer")
    gamer_to_collector = world.get_entrance("Pocket Gamer to Pocket Collector")
    collector_to_rookie = world.get_entrance("Pocket Collector to Pocket Rookie")
    rookie_to_player = world.get_entrance("Pocket Rookie to Pocket Player")
    player_to_pro = world.get_entrance("Pocket Player to Pocket Game Pro")
    pro_to_ace = world.get_entrance("Pocket Game Pro to Pocket Ace")
    market_to_lotto = world.get_entrance("MuuMuu Market to MuuMuu Lottery")
    park_to_black = world.get_entrance("MuuMuu Park to Black Market")

    world.set_rule(fan_to_gamer, Has("Star", count=5))
    world.set_rule(gamer_to_collector, Has("Star", count=15))
    world.set_rule(collector_to_rookie, Has("Star", count=27))
    world.set_rule(rookie_to_player, Has("Star", count=41))
    world.set_rule(player_to_pro, Has("Star", count=57))
    world.set_rule(pro_to_ace, Has("Star", count=75))
    world.set_rule(market_to_lotto, Has("Sleeping MuuMuu Woken"))
    world.set_rule(park_to_black, Has(names.C1_U))

def set_game_rules(world: PocketMuuMuuWorld, unlock: str, star1: str, star2: str, star3: str, hint: str) -> None:
    can_play = Has(unlock) #Can play if PocketGame was unlocked
    world.set_rule(world.get_location(star1), can_play) #If player has PG, can earn stars
    world.set_rule(world.get_location(star2), can_play)
    world.set_rule(world.get_location(star3), can_play)
    world.set_rule(world.get_location(star1 + " (Event)"), can_play)
    world.set_rule(world.get_location(star2 + " (Event)"), can_play)
    world.set_rule(world.get_location(star3 + " (Event)"), can_play)
    world.set_rule(world.get_location(hint), can_play) #If player has PG, can buy hint

def set_all_location_rules(world: PocketMuuMuuWorld) -> None:
    world.set_rule(world.get_location(names.S2), Has(names.PG71_U)) #Receving the 2nd starter game from Baron, after earning all 3 stars in Safe Buster

    #Sleeping MuuMuu
    world.set_rule(world.get_location(names.P1_W), can_reach_sleepingmuu)
    world.set_rule(world.get_location(names.PT2_P), can_reach_sleepingmuu)
    world.set_rule(world.get_location("Sleeping MuuMuu Woken (Event)"), can_reach_sleepingmuu)
    #Jump Shoes box
    world.set_rule(world.get_location(names.P2_P), can_reach_jumpshoes)
    #Rachel A.I. box
    world.set_rule(world.get_location(names.P3_P), can_reach_rachel)

    #Dojo ranks
    world.set_rule(world.get_location(names.D2), Has("Star", count=5))
    world.set_rule(world.get_location(names.D3), Has("Star", count=15))
    world.set_rule(world.get_location(names.D4), Has("Star", count=27))
    world.set_rule(world.get_location(names.D5), Has("Star", count=41))
    world.set_rule(world.get_location(names.D6), Has("Star", count=57))
    world.set_rule(world.get_location(names.D7), Has("Star", count=75))
    world.set_rule(world.get_location(names.D8), Has("Star", count=95))
    world.set_rule(world.get_location(names.D9), Has("Star", count=117))
    world.set_rule(world.get_location(names.D10), Has("Star", count=143))
    world.set_rule(world.get_location(names.D11), Has("Star", count=173))
    world.set_rule(world.get_location(names.D12), Has("Star", count=213))

    #Safe Buster, from Baron while owning 99 Pocket Games and Pocket Tools
    world.set_rule(world.get_location(names.PG71_P), HasFromListUnique(*all_pocket_games, *all_pocket_tools, count=99))

    set_game_rules(world, names.PG1_U, names.PG1_S1, names.PG1_S2, names.PG1_S3, names.PG1_H)  #Black Jack
    set_game_rules(world, names.PG2_U, names.PG2_S1, names.PG2_S2, names.PG2_S3, names.PG2_H)  #Slot Machine
    set_game_rules(world, names.PG3_U, names.PG3_S1, names.PG3_S2, names.PG3_S3, names.PG3_H)  #Fill In Game
    set_game_rules(world, names.PG4_U, names.PG4_S1, names.PG4_S2, names.PG4_S3, names.PG4_H)  #Drop Zone
    set_game_rules(world, names.PG5_U, names.PG5_S1, names.PG5_S2, names.PG5_S3, names.PG5_H)  #Drop Ball
    set_game_rules(world, names.PG6_U, names.PG6_S1, names.PG6_S2, names.PG6_S3, names.PG6_H)  #Building Destruction
    set_game_rules(world, names.PG7_U, names.PG7_S1, names.PG7_S2, names.PG7_S3, names.PG7_H)  #Quarky
    set_game_rules(world, names.PG8_U, names.PG8_S1, names.PG8_S2, names.PG8_S3, names.PG8_H)  #Hit and Blow
    set_game_rules(world, names.PG9_U, names.PG9_S1, names.PG9_S2, names.PG9_S3, names.PG9_H)  #2D Lost
    set_game_rules(world, names.PG10_U, names.PG10_S1, names.PG10_S2, names.PG10_S3, names.PG10_H)  #Miniature Golf
    set_game_rules(world, names.PG11_U, names.PG11_S1, names.PG11_S2, names.PG11_S3, names.PG11_H)  #UFO Abduction
    set_game_rules(world, names.PG12_U, names.PG12_S1, names.PG12_S2, names.PG12_S3, names.PG12_H)  #Hey Gunman
    set_game_rules(world, names.PG13_U, names.PG13_S1, names.PG13_S2, names.PG13_S3, names.PG13_H)  #Pinball
    set_game_rules(world, names.PG14_U, names.PG14_S1, names.PG14_S2, names.PG14_S3, names.PG14_H)  #Daruma Doll
    set_game_rules(world, names.PG15_U, names.PG15_S1, names.PG15_S2, names.PG15_S3, names.PG15_H)  #Pumping Crash!
    set_game_rules(world, names.PG16_U, names.PG16_S1, names.PG16_S2, names.PG16_S3, names.PG16_H)  #Timer Game
    set_game_rules(world, names.PG17_U, names.PG17_S1, names.PG17_S2, names.PG17_S3, names.PG17_H)  #Dungeon Dandy Jr
    set_game_rules(world, names.PG18_U, names.PG18_S1, names.PG18_S2, names.PG18_S3, names.PG18_H)  #Kojo Press
    set_game_rules(world, names.PG19_U, names.PG19_S1, names.PG19_S2, names.PG19_S3, names.PG19_H)  #Arithmetic Game
    set_game_rules(world, names.PG20_U, names.PG20_S1, names.PG20_S2, names.PG20_S3, names.PG20_H)  #Chemistry Game
    set_game_rules(world, names.PG21_U, names.PG21_S1, names.PG21_S2, names.PG21_S3, names.PG21_H)  #Geography Game
    set_game_rules(world, names.PG22_U, names.PG22_S1, names.PG22_S2, names.PG22_S3, names.PG22_H)  #Fishing Game
    set_game_rules(world, names.PG23_U, names.PG23_S1, names.PG23_S2, names.PG23_S3, names.PG23_H)  #Apollo Shuttle
    set_game_rules(world, names.PG24_U, names.PG24_S1, names.PG24_S2, names.PG24_S3, names.PG24_H)  #Auto Racing
    set_game_rules(world, names.PG25_U, names.PG25_S1, names.PG25_S2, names.PG25_S3, names.PG25_H)  #Block Out
    set_game_rules(world, names.PG26_U, names.PG26_S1, names.PG26_S2, names.PG26_S3, names.PG26_H)  #Block Out 2
    set_game_rules(world, names.PG27_U, names.PG27_S1, names.PG27_S2, names.PG27_S3, names.PG27_H)  #Block Out 3
    set_game_rules(world, names.PG28_U, names.PG28_S1, names.PG28_S2, names.PG28_S3, names.PG28_H)  #Rhythm Muu Muu
    set_game_rules(world, names.PG29_U, names.PG29_S1, names.PG29_S2, names.PG29_S3, names.PG29_H)  #Love & Darts
    set_game_rules(world, names.PG30_U, names.PG30_S1, names.PG30_S2, names.PG30_S3, names.PG30_H)  #Astro Fighter
    set_game_rules(world, names.PG31_U, names.PG31_S1, names.PG31_S2, names.PG31_S3, names.PG31_H)  #Bomb Sanpei
    set_game_rules(world, names.PG32_U, names.PG32_S1, names.PG32_S2, names.PG32_S3, names.PG32_H)  #Youth Memory
    set_game_rules(world, names.PG33_U, names.PG33_S1, names.PG33_S2, names.PG33_S3, names.PG33_H)  #Muu Muu Fighter
    set_game_rules(world, names.PG34_U, names.PG34_S1, names.PG34_S2, names.PG34_S3, names.PG34_H)  #Wack-A-Mole
    set_game_rules(world, names.PG35_U, names.PG35_S1, names.PG35_S2, names.PG35_S3, names.PG35_H)  #Cast Lure
    set_game_rules(world, names.PG36_U, names.PG36_S1, names.PG36_S2, names.PG36_S3, names.PG36_H)  #Curling
    set_game_rules(world, names.PG37_U, names.PG37_S1, names.PG37_S2, names.PG37_S3, names.PG37_H)  #Skiing
    set_game_rules(world, names.PG38_U, names.PG38_S1, names.PG38_S2, names.PG38_S3, names.PG38_H)  #Driving2000
    set_game_rules(world, names.PG39_U, names.PG39_S1, names.PG39_S2, names.PG39_S3, names.PG39_H)  #Goldfish Scooping
    set_game_rules(world, names.PG40_U, names.PG40_S1, names.PG40_S2, names.PG40_S3, names.PG40_H)  #Gun & Wine
    set_game_rules(world, names.PG41_U, names.PG41_S1, names.PG41_S2, names.PG41_S3, names.PG41_H)  #MuuMuu Counting
    set_game_rules(world, names.PG42_U, names.PG42_S1, names.PG42_S2, names.PG42_S3, names.PG42_H)  #This Face 110
    set_game_rules(world, names.PG43_U, names.PG43_S1, names.PG43_S2, names.PG43_S3, names.PG43_H)  #Assembly Kiwi
    set_game_rules(world, names.PG44_U, names.PG44_S1, names.PG44_S2, names.PG44_S3, names.PG44_H)  #Super Catch
    set_game_rules(world, names.PG45_U, names.PG45_S1, names.PG45_S2, names.PG45_S3, names.PG45_H)  #Run Run Bingo
    set_game_rules(world, names.PG46_U, names.PG46_S1, names.PG46_S2, names.PG46_S3, names.PG46_H)  #Stay Awake
    set_game_rules(world, names.PG47_U, names.PG47_S1, names.PG47_S2, names.PG47_S3, names.PG47_H)  #Quoits
    set_game_rules(world, names.PG48_U, names.PG48_S1, names.PG48_S2, names.PG48_S3, names.PG48_H)  #Lonely Sniper
    set_game_rules(world, names.PG49_U, names.PG49_S1, names.PG49_S2, names.PG49_S3, names.PG49_H)  #Land Mines
    set_game_rules(world, names.PG50_U, names.PG50_S1, names.PG50_S2, names.PG50_S3, names.PG50_H)  #Rearguard 3rd Class Soldier
    set_game_rules(world, names.PG51_U, names.PG51_S1, names.PG51_S2, names.PG51_S3, names.PG51_H)  #Higashi Game
    set_game_rules(world, names.PG52_U, names.PG52_S1, names.PG52_S2, names.PG52_S3, names.PG52_H)  #Sinking Strategy
    set_game_rules(world, names.PG53_U, names.PG53_S1, names.PG53_S2, names.PG53_S3, names.PG53_H)  #Cosmic Nova
    set_game_rules(world, names.PG54_U, names.PG54_S1, names.PG54_S2, names.PG54_S3, names.PG54_H)  #My Teacher Is A Bully
    set_game_rules(world, names.PG55_U, names.PG55_S1, names.PG55_S2, names.PG55_S3, names.PG55_H)  #Snake
    set_game_rules(world, names.PG56_U, names.PG56_S1, names.PG56_S2, names.PG56_S3, names.PG56_H)  #Dragster Challenge
    set_game_rules(world, names.PG57_U, names.PG57_S1, names.PG57_S2, names.PG57_S3, names.PG57_H)  #Hopping Flash!
    set_game_rules(world, names.PG58_U, names.PG58_S1, names.PG58_S2, names.PG58_S3, names.PG58_H)  #The Pager
    set_game_rules(world, names.PG59_U, names.PG59_S1, names.PG59_S2, names.PG59_S3, names.PG59_H)  #Fly Fighter
    set_game_rules(world, names.PG60_U, names.PG60_S1, names.PG60_S2, names.PG60_S3, names.PG60_H)  #Long Graceful Jump
    set_game_rules(world, names.PG61_U, names.PG61_S1, names.PG61_S2, names.PG61_S3, names.PG61_H)  #100 Meter Run
    set_game_rules(world, names.PG62_U, names.PG62_S1, names.PG62_S2, names.PG62_S3, names.PG62_H)  #Ball Roller
    set_game_rules(world, names.PG63_U, names.PG63_S1, names.PG63_S2, names.PG63_S3, names.PG63_H)  #800 Meter Run
    set_game_rules(world, names.PG64_U, names.PG64_S1, names.PG64_S2, names.PG64_S3, names.PG64_H)  #Three Legged Race
    set_game_rules(world, names.PG65_U, names.PG65_S1, names.PG65_S2, names.PG65_S3, names.PG65_H)  #Independent Tank Unit
    set_game_rules(world, names.PG66_U, names.PG66_S1, names.PG66_S2, names.PG66_S3, names.PG66_H)  #Swing Jumper
    set_game_rules(world, names.PG67_U, names.PG67_S1, names.PG67_S2, names.PG67_S3, names.PG67_H)  #Weather Forcast Battle
    set_game_rules(world, names.PG68_U, names.PG68_S1, names.PG68_S2, names.PG68_S3, names.PG68_H)  #Boat Race
    set_game_rules(world, names.PG69_U, names.PG69_S1, names.PG69_S2, names.PG69_S3, names.PG69_H)  #3D Maze
    set_game_rules(world, names.PG70_U, names.PG70_S1, names.PG70_S2, names.PG70_S3, names.PG70_H)  #Jungle Treasure
    set_game_rules(world, names.PG71_U, names.PG71_S1, names.PG71_S2, names.PG71_S3, names.PG71_H)  #Safe Buster


def set_completion_condition(world: PocketMuuMuuWorld) -> None:
    #The victory event's rule depends on the Goal the player chose in their YAML
    goal = world.options.goal.value
    victory = world.get_location("Pocket Game Master")

    if goal == Goal.option_rank:
        #Reach the chosen rank, which needs a set number of stars
        stars_needed = goal_rank_stars[world.options.goal_rank.value]
        world.set_rule(victory, Has("Star", count=stars_needed))
    elif goal == Goal.option_single_star:
        #Owning every PocketGame means you can earn a star in each one
        world.set_rule(victory, HasAll(*all_pocket_games))
    elif goal == Goal.option_custom_star:
        #Earn the number of stars the player chose
        world.set_rule(victory, Has("Star", count=world.options.goal_star_count.value))
    elif goal == Goal.option_all_pocketstation:
        #Own every PocketGame and PocketTool
        world.set_rule(victory, HasAll(*all_pocket_games, *all_pocket_tools))

    world.set_completion_rule(Has("Victory"))