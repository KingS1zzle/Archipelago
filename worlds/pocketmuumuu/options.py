from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

class StartingGamePool(Choice):
    """
    Which items your starting item can be picked from.
    Quarky: This is your vanilla starting PocketGame.
    Auto Racing: This is your vanilla starting PocketGame.
    Vanilla: Random pick between the two vanilla choices.
    Vanilla to Rank: Quarky, Auto Racing, or any game sold in the stores up to that rank.
    Full Random: Any PocketGame or PocketTool.
    """
    display_name = "Starting Game Pool"
    option_quarky = 0
    option_auto_racing = 1
    option_vanilla = 2
    option_vanilla_to_fan = 3
    option_vanilla_to_gamer = 4
    option_vanilla_to_collector = 5
    option_vanilla_to_rookie = 6
    option_vanilla_to_player = 7
    option_vanilla_to_pro = 8
    option_vanilla_to_ace = 9
    option_full_random = 10
    default = 2

class StartingMu(Range):
    """
    How much Mu Baron Aloha will give you at the start of the game.
    """
    display_name = "Starting Mu"
    range_start = 0
    range_end = 500000
    default = 10000

class DisableStarHints(Toggle):
    """
    When you receive a game specific hint you will always receive 3 hints.
    Each hint corresponds to what gets sent under that star's check.
    If you'd rather keep the checks a secret, enable this option.
    """
    display_name = "Disable Star Hints"

class Goal(Choice):
    """
    What you need to do to win.
    Rank: Reach the rank set in Goal Rank.
    Single Star: Earn at least one star in every PocketGame.
    Custom Star: Earn the number of stars set in Goal Star Count.
    All PocketStation: Own every PocketGame and PocketTool.
    """
    display_name = "Victory Goal"
    option_rank = 0
    option_single_star = 1
    option_custom_star = 2
    option_all_pocketstation = 3
    default = 3

class GoalRank(Choice):
    """
    Only used when Goal is Rank. The rank you need to reach to win.
    Gamer - 5 stars needed,
    Collector - 15 stars needed,
    Rookie - 27 stars needed,
    Player - 41 stars needed,
    Game Pro - 57 stars needed,
    Ace - 75 stars needed,
    Captain - 95 stars needed,
    Hero - 117 stars needed,
    Medalist - 143 stars needed,
    Champion - 173 stars needed,
    Game Master - all 213 stars needed.
    """
    display_name = "Goal Rank"
    option_gamer = 1
    option_collector = 2
    option_rookie = 3
    option_player = 4
    option_game_pro = 5
    option_ace = 6
    option_captain = 7
    option_hero = 8
    option_medalist = 9
    option_champion = 10
    option_game_master = 11
    default = 11

class GoalStarCount(Range):
    """
    Only used when Goal is Custom Star. How many stars you need to win.
    """
    display_name = "Goal Star Count"
    range_start = 1
    range_end = 213
    default = 100

class TrapChance(Range):
    """
    Percentage chance that any filler item will be a trap instead of Mu.
    """
    display_name = "Trap Chance"
    range_start = 0
    range_end = 75
    default = 0

class Tax5Weight(Range):
    """
    How often the 5% Tax appears.
    Higher numbers make it more common. 0 removes it.
    Only used when Trap Chance is above 0.
    """
    display_name = "Tax 5% Trap Weight"
    range_start = 0
    range_end = 10
    default = 5

class Tax15Weight(Range):
    """
    How often the 15% Tax appears.
    Higher numbers make it more common. 0 removes it.
    Only used when Trap Chance is above 0.
    """
    display_name = "Tax 15% Trap Weight"
    range_start = 0
    range_end = 10
    default = 5

class Tax25Weight(Range):
    """
    How often the 25% Tax appears.
    Higher numbers make it more common. 0 removes it.
    Only used when Trap Chance is above 0.
    """
    display_name = "Tax 25% Trap Weight"
    range_start = 0
    range_end = 10
    default = 5

class MorningWeight(Range):
    """
    How often a Morning time change trap will appear.
    Higher numbers make it more common. 0 removes it.
    Only used when Trap Chance is above 0.
    """
    display_name = "Morning - Time Change Trap Weight"
    range_start = 0
    range_end = 10
    default = 5

class DayWeight(Range):
    """
    How often a Day time change trap will appear.
    Higher numbers make it more common. 0 removes it.
    Only used when Trap Chance is above 0.
    """
    display_name = "Day - Time Change Trap Weight"
    range_start = 0
    range_end = 10
    default = 5

class EveningWeight(Range):
    """
    How often an Evening time change trap will appear.
    Higher numbers make it more common. 0 removes it.
    Only used when Trap Chance is above 0.
    """
    display_name = "Evening - Time Change Trap Weight"
    range_start = 0
    range_end = 10
    default = 5

class NightWeight(Range):
    """
    How often a Night time change trap will appear.
    Higher numbers make it more common. 0 removes it.
    Only used when Trap Chance is above 0.
    """
    display_name = "Night - Time Change Trap Weight"
    range_start = 0
    range_end = 10
    default = 5

class FrameSwapWeight(Range):
    """
    How often the Frame Swap appears.
    Higher numbers make it more common. 0 removes it.
    Only used when Trap Chance is above 0.
    """
    display_name = "Frame Swap Trap Weight"
    range_start = 0
    range_end = 10
    default = 5

@dataclass
class PMMOptions(PerGameCommonOptions):
    starting_game_pool: StartingGamePool
    starting_mu: StartingMu
    disable_star_hints: DisableStarHints
    goal: Goal
    goal_rank: GoalRank
    goal_star_count: GoalStarCount
    trap_chance: TrapChance
    tax5_weight: Tax5Weight
    tax15_weight: Tax15Weight
    tax25_weight: Tax25Weight
    morning_weight: MorningWeight
    day_weight: DayWeight
    evening_weight: EveningWeight
    night_weight: NightWeight
    frame_swap_weight: FrameSwapWeight

option_groups = [
    OptionGroup(
        "Starting Options",
        [StartingGamePool, StartingMu],
    ),
    OptionGroup(
        "Hint Options",
        [DisableStarHints],
    ),
    OptionGroup(
        "Goal Options",
        [Goal, GoalRank, GoalStarCount],
    ),
    OptionGroup(
        "Trap Options",
        [TrapChance, Tax5Weight, Tax15Weight, Tax25Weight, MorningWeight, DayWeight, EveningWeight, NightWeight, FrameSwapWeight],
    ),
]

option_presets = {
    "Vanilla": {
        "starting_game_pool": "vanilla",
        "starting_mu": 10000,
        "goal": "all_pocketstation",
        "trap_chance": 0,
    },
    "Quick": {
        "starting_game_pool": "vanilla_to_gamer",
        "starting_mu": 20000,
        "goal": "rank",
        "goal_rank": "ace",
        "trap_chance": 10,
    },
    "Random": {
        "starting_game_pool": "full_random",
        "starting_mu": 5000,
        "goal": "custom_star",
        "goal_star_count": 150,
        "trap_chance": 50,
        "tax25_weight": 2,
    },
}