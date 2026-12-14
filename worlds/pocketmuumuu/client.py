from __future__ import annotations

import logging
import random
from typing import TYPE_CHECKING

from NetUtils import ClientStatus
import worlds._bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

from . import locations, items, names
from .options import Goal

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext

logger = logging.getLogger("Client")

PMM_CURRENT_SCENE = 0x03C0B4 #Current scene (2 = New Game, 3 = Return Park, 4 = Return Izakaya, 5 = Return Market, 6 Park, 7 Izakaya, 8 Market, 9 = Title, 0a = Continued)
PMM_CLOCK = 0x03C0D8 #Time itself, including date
PMM_MU = 0x010814
PMM_RANK = 0x010917
UNLOCKABLES_START = 0x010818
GAME_RECORD_SIZE = 0x28
UNUSED_SAVEDATA = 0x0108C0 #Unused save space for APWorld
RECEIVED_ITEMS = 0x0108C4 #How many AP items were given
SELECTED_FRAME = 0x0C8FB0 #Only holds value when in Izakaya. Resets to 1E every visit

PMM_TOTALPOCKET = [items.game_unlock_items, items.tool_unlock_items]
PMM_RANK_UNLOCK = [
    locations.fan_unlock_locations, locations.gamer_unlock_locations, locations.collector_unlock_locations, locations.rookie_unlock_locations,
    locations.player_unlock_locations, locations.pro_unlock_locations, locations.ace_unlock_locations
]
PMM_STORES_UNLOCK = [
    locations.muu24_unlock_locations, locations.construction_unlock_locations, locations.hint_locations,
    locations.lottery_unlock_locations
]
PMM_PARK_UNLOCK = [ locations.park_unlock_locations, locations.black_unlock_locations ]
PMM_SPECIAL_UNLOCK = [ locations.special_locations ]

PMM_RECEIVED = [
    items.game_unlock_items, items.tool_unlock_items, items.hint_items,
    items.construction_items, items.park_items, items.lottery_items
]

MU_AMOUNTS = {
    names.MU1: 1,
    names.MU25: 25,
    names.MU50: 50,
    names.MU100: 100,
    names.MU500: 500,
    names.MU1000: 1000,
    names.MU2500: 2500,
    names.MU5000: 5000,
}

TIME_HOURS = {
    names.T1: 7,
    names.T2: 12,
    names.T3: 18,
    names.T4: 23,
}

TAX_PERCENT = {
    names.TAX5: 5,
    names.TAX15: 15,
    names.TAX25: 25,
}

FRAME_SWAP = names.FS
FRAME_OWNED = {
    0x1C: names.L8_U,
    0x1D: names.L7_U,
    0x1E: names.L10_U,
    0x1F: names.L6_U,
    0x20: names.L9_U,
}

class PocketMuuMuuClient(BizHawkClient):
    game = "Pocket MuuMuu"
    system = "PSX"
# patch_suffix = ".apPMM" (use if game needs a patch)
    def __init__(self) -> None:
        super().__init__()
        self.last_scene = None
        self.frameswap_queue = 0
        self.locked_frame = None

    async def validate_rom(self, ctx: "BizHawkClientContext") -> bool:
        game_id = (await bizhawk.read(ctx.bizhawk_ctx, [(0x009e19, 11, "MainRAM")]))[0]
        if game_id == b"SCPS_100.76":
            ctx.game = self.game
            ctx.items_handling = 0b111
            ctx.want_slot_data = True
            return True
        return False

    async def game_watcher(self, ctx: "BizHawkClientContext") -> None:
        from worlds._bizhawk import read, write
        if not ctx.server or not ctx.server.socket.open or ctx.server.socket.closed or ctx.slot_data is None:
            return
        
        pmm_key: str = f"PMM_{ctx.team}_{ctx.slot}" #Create unique key based on user's team and slot.
        ctx.set_notify(pmm_key)
        if pmm_key not in ctx.stored_data:
            return
        
        current_scene, clock, rank, mu, star_ram, unused_savedata, received_items, owned_ram = await read(ctx.bizhawk_ctx, [
            (PMM_CURRENT_SCENE, 1, "MainRAM"),
            (PMM_CLOCK, 4, "MainRAM"),
            (PMM_RANK, 1, "MainRAM"),
            (PMM_MU, 4, "MainRAM"),
            (0x01091C, 71 * GAME_RECORD_SIZE, "MainRAM"),
            (UNUSED_SAVEDATA, 4, "MainRAM"),
            (RECEIVED_ITEMS, 4, "MainRAM"),
            (UNLOCKABLES_START, 3072, "MainRAM"),
        ])

        current_mu = int.from_bytes(mu, "little")
        current_time = int.from_bytes(clock, "little")
        pmm_data = ctx.stored_data[pmm_key] or {}
        saved_mu = pmm_data.get("mu")

        if current_scene[0] in (0, 1, 9):
            return  #Player is on title
        if current_scene[0] == 2: #Player has started a new game
            if saved_mu is None:
                starting_mu = ctx.slot_data["starting_mu"]
                items_given = 0
            else:
                starting_mu = saved_mu
                items_given = len(ctx.items_received)

            star_restore = bytearray(71 * 40)
            for star_id, address, bit in locations.star_locations.values():
                if star_id in ctx.checked_locations:
                    star_restore[address-0x01091C] |= bit

            rank_restore = 0
            for rank_id, address, value in locations.rank_locations.values():
                if rank_id in ctx.checked_locations and value > rank_restore:
                    rank_restore = value

            for item in ctx.items_received:
                if item.location == -2:
                    starter = ctx.item_names.lookup_in_game(item.item)
                    logger.info(f"Baron Aloha sends his regards and gives you {starter}!")

            await write(ctx.bizhawk_ctx, [
                (PMM_CURRENT_SCENE, bytes([0x0A]), "MainRAM"), #Skipping intro, to get straight into the game
                (UNUSED_SAVEDATA, ctx.server_seed_name[-4:].encode(), "MainRAM"), #Writing seed id to unused save storage
                (RECEIVED_ITEMS, items_given.to_bytes(4, "little"), "MainRAM"), #AP Items, turns into none if its first boot
                (PMM_MU, starting_mu.to_bytes(4, "little"), "MainRAM"), #Write chosen options.StartingMu to save data
                (0x01091C, bytes(star_restore), "MainRAM"), #Star addresses for restoring unlocked stars if player starts new game, ie forgot to save
                (PMM_RANK, bytes([rank_restore]), "MainRAM"), #Rank address for restoring rank if player starts new game, ie forgot to save
            ])
            return
        
        if unused_savedata != ctx.server_seed_name[-4:].encode():
            logger.info("Mismatching save data, please start a new file.")
            logger.info("Disconnecting from server, please reconnect at the title screen.")
            await ctx.disconnect()
            return

        items_given = int.from_bytes(received_items, "little")
        if items_given < len(ctx.items_received):
            for item in ctx.items_received[items_given:]:
                name = ctx.item_names.lookup_in_game(item.item)
                if name in MU_AMOUNTS:
                    current_mu += MU_AMOUNTS[name]
                elif name in TAX_PERCENT:
                    logger.info(f"Baron Aloha sends you a taxation bill! {current_mu * TAX_PERCENT[name] // 100} Mu has been taken from your account!")
                    current_mu -= current_mu * TAX_PERCENT[name] // 100
                elif name in TIME_HOURS:
                    seconds_today = current_time % 86400
                    target = TIME_HOURS[name] * 3600
                    if target <= seconds_today:
                        target += 86400
                    current_time = current_time - seconds_today + target
                elif name == FRAME_SWAP:
                    self.frameswap_queue += 1
            await write(ctx.bizhawk_ctx, [
            (PMM_MU, current_mu.to_bytes(4, "little"), "MainRAM"),
            (PMM_CLOCK, current_time.to_bytes(4, "little"), "MainRAM"),
            (RECEIVED_ITEMS, len(ctx.items_received).to_bytes(4, "little"), "MainRAM"),
        ])    
        
        if current_mu != saved_mu:
            await ctx.send_msgs([{
            "cmd": "Set", 
            "key": pmm_key, 
            "default": {},
            "operations": [{
                "operation": "update",
                "value": {"mu": current_mu}
                }],
            }])

        new_checks = []
        for star_id, address, bit in locations.star_locations.values():
            if star_id not in ctx.checked_locations:
                if star_ram[address - 0x01091C] & bit: new_checks.append(star_id)

        for hint_id, address, value in locations.hint_locations.values():
            if hint_id not in ctx.checked_locations:
                if star_ram[address - 2 - 0x01091C] == 0x07: new_checks.append(hint_id)

        for rank_id, address, value in locations.rank_locations.values():
            if rank_id not in ctx.checked_locations:
                if rank[0] >= value: new_checks.append(rank_id)
        
        writes = []
        received_ids = {item.item for item in ctx.items_received}
        if current_scene[0] == 6: #MuuMuu Park, place locations sent
            for table in PMM_PARK_UNLOCK:
                for location_id, address, value in table.values():
                    if current_scene[0] != self.last_scene: #Mem != Delta
                        if location_id in ctx.checked_locations:
                            writes.append((address, bytes([value]), "MainRAM"))
                        else:
                            writes.append((address, bytes([0]), "MainRAM"))
                    elif location_id not in ctx.checked_locations and owned_ram[address - UNLOCKABLES_START] == value:
                        new_checks.append(location_id)
        elif current_scene[0] == 8: #MuuMuu Market, place locations sent
            for table in PMM_RANK_UNLOCK + PMM_STORES_UNLOCK + PMM_SPECIAL_UNLOCK:
                for location_id, address, value in table.values():
                    if current_scene[0] != self.last_scene: #Mem != Delta
                        if location_id in ctx.checked_locations:
                            writes.append((address, bytes([value]), "MainRAM"))
                        else:
                            writes.append((address, bytes([0]), "MainRAM"))
                    elif location_id not in ctx.checked_locations and owned_ram[address - UNLOCKABLES_START] == value:
                        new_checks.append(location_id)
            lottery_id, lottery_address, lottery_value = items.park_items[names.L_U]
            if lottery_id in received_ids:
                writes.append((lottery_address, bytes([lottery_value]), "MainRAM"))
            else:
                writes.append((lottery_address, bytes([0]), "MainRAM"))
        else: #If player isnt in Park or Market, restore items
            for table in PMM_RECEIVED:
                for item_id, address, value in table.values():
                    if item_id in received_ids:
                        writes.append((address, bytes([value]), "MainRAM"))
                    else:
                        writes.append((address, bytes([0]), "MainRAM"))
        if current_scene[0] != 7:
            self.locked_frame = None
        else:
            if self.locked_frame is None and self.frameswap_queue > 0:
                owned = []
                for frame, frame_name in FRAME_OWNED.items():
                    if frame != 0x1E and items.lottery_items[frame_name][0] in received_ids:
                        owned.append(frame)
                if owned:
                    self.locked_frame = random.choice(owned)
                    logger.info("Frame Swap! Enjoy this new frame for the duration of this Izakaya visit!")
                self.frameswap_queue -= 1
            if self.locked_frame is not None:  # keep it locked
                writes.append((SELECTED_FRAME, self.locked_frame.to_bytes(4, "little"), "MainRAM"))
        await write(ctx.bizhawk_ctx, writes)
        self.last_scene = current_scene[0]

        pocket_ids = {item_id for table in PMM_TOTALPOCKET for item_id, address, value in table.values()}
        pocket_count = len(received_ids & pocket_ids)
        if (pocket_count >= 99 and locations.location_table[names.PG71_P] not in (ctx.checked_locations | ctx.locations_checked)):
            new_checks.append(locations.location_table[names.PG71_P])
            logger.info("You own 99 PocketGames and PocketTools! Baron Aloha sends you PG #71: Safe Buster.")

        hint_ids = {hint_id for hint_id, address, value in locations.hint_locations.values()}
        for new_check_id in new_checks:
            if new_check_id not in ctx.locations_checked:
                ctx.locations_checked.add(new_check_id)
                location = ctx.location_names.lookup_in_game(new_check_id)
                logger.info(
                    f'New Check: {location} ({len(ctx.locations_checked)}/'
                    f'{len(ctx.missing_locations) + len(ctx.checked_locations)})')
                await ctx.send_msgs([{"cmd": 'LocationChecks', "locations": [new_check_id]}])
                if new_check_id in hint_ids and ctx.slot_data["disable_star_hints"] == 0:
                    await ctx.send_msgs([{"cmd": "LocationScouts", "locations": [new_check_id - 3, new_check_id - 2, new_check_id - 1], "create_as_hint": 2}])

        goal_met = False
        if ctx.slot_data["goal"] == Goal.option_rank:
            goal_met = rank[0] >= ctx.slot_data["goal_rank"]
        elif ctx.slot_data["goal"] == Goal.option_single_star:
            games_with_star = 0
            for game in range(71):
                if star_ram[game * 40] !=0:
                    games_with_star += 1
            if games_with_star == 71:
                goal_met = True
        elif ctx.slot_data["goal"] == Goal.option_custom_star:
            star_count = 0
            for star_id, address, bit in locations.star_locations.values():
                if star_ram[address - 0x01091C] & bit:
                    star_count +=1
            if star_count >= ctx.slot_data["goal_star_count"]:
                goal_met = True
        elif ctx.slot_data["goal"] == Goal.option_all_pocketstation:
            goal_met = pocket_count >= 101

        if goal_met and not ctx.finished_game:
            ctx.finished_game = True
            await ctx.send_msgs([{"cmd": "StatusUpdate", "status": ClientStatus.CLIENT_GOAL}])

#TODO
#Find the address in which tells me which shop is currently open.
#Create new option to section off PocketStation games that arnt wanted in the pool, might have to update custom stars to add up avaiable stars to the player.
#Update stars for finishing/forfiting seads. Currently Player still needs to earn stars without reward.
#Create new option for disabling stars based on prefrence.