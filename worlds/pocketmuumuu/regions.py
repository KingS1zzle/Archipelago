from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import PocketMuuMuuWorld

def create_and_connect_regions(world: PocketMuuMuuWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: PocketMuuMuuWorld) -> None:
    islands = Region("Islands", world.player, world.multiworld)
    izakaya = Region("Izakaya Island", world.player, world.multiworld)
    market = Region("MuuMuu Market", world.player, world.multiworld)
    dojo = Region("Aloha Dojo", world.player, world.multiworld)
    fan = Region("Pocket Fan", world.player, world.multiworld)
    gamer = Region("Pocket Gamer", world.player, world.multiworld)
    collector = Region("Pocket Collector", world.player, world.multiworld)
    rookie = Region("Pocket Rookie", world.player, world.multiworld)
    player = Region("Pocket Player", world.player, world.multiworld)
    pro = Region("Pocket Game Pro", world.player, world.multiworld)
    ace = Region("Pocket Ace", world.player, world.multiworld)
    lotto = Region("MuuMuu Lottery", world.player, world.multiworld)
    construction = Region("MuuMuu Construction", world.player, world.multiworld)
    park = Region("MuuMuu Park", world.player, world.multiworld)
    black = Region("Black Market", world.player, world.multiworld)

    regions = [islands, izakaya, market, dojo, fan, gamer, collector, rookie, player, pro, ace, lotto, construction, park, black]

    world.multiworld.regions += regions

def connect_regions(world: PocketMuuMuuWorld) -> None:
    islands  = world.get_region("Islands")
    izakaya = world.get_region("Izakaya Island")
    market = world.get_region("MuuMuu Market")
    dojo = world.get_region("Aloha Dojo")
    fan = world.get_region("Pocket Fan")
    gamer = world.get_region("Pocket Gamer")
    collector = world.get_region("Pocket Collector")
    rookie = world.get_region("Pocket Rookie")
    player = world.get_region("Pocket Player")
    pro = world.get_region("Pocket Game Pro")
    ace = world.get_region("Pocket Ace")
    lotto = world.get_region("MuuMuu Lottery")
    construction = world.get_region("MuuMuu Construction")
    park = world.get_region("MuuMuu Park")
    black = world.get_region("Black Market")


    #Areas from island select
    islands.connect(izakaya, "Islands to Izakaya Island")
    islands.connect(market, "Islands to MuuMuu Market")
    islands.connect(park, "Islands to MuuMuu Park")

    #Market Stores
    market.connect(dojo, "MuuMuu Market to Aloha Dojo")
    market.connect(lotto, "MuuMuu Market to MuuMuu Lottery")
    market.connect(construction, "MuuMuu Market to MuuMuu Construction")
    #Ranks that unlock more stuff to buy
    market.connect(fan, "MuuMuu Market to Pocket Fan")
    fan.connect(gamer, "Pocket Fan to Pocket Gamer")
    gamer.connect(collector, "Pocket Gamer to Pocket Collector")
    collector.connect(rookie, "Pocket Collector to Pocket Rookie")
    rookie.connect(player, "Pocket Rookie to Pocket Player")
    player.connect(pro, "Pocket Player to Pocket Game Pro")
    pro.connect(ace, "Pocket Game Pro to Pocket Ace")

    #Hidden exclusive shop in MuuMuu Park
    park.connect(black, "MuuMuu Park to Black Market")
