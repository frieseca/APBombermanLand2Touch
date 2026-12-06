from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle


class HighScores(Toggle):
    display_name = "High Scores"

class RequireFinalBoss(Toggle):
    display_name = "Require Evil Bomber Defeat"

class LocationChecks(Toggle):
    display_name = "New Rooms Are Checks"

class ExtraStars(Range):
    display_name = "Extra Star Pieces"
    range_start = 0
    range_end = 20
    default = 0

class ExtraMoons(Range):
    display_name = "Extra Moon Pieces"
    range_start = 0
    range_end = 20
    default = 0

class ExtraSuns(Range):
    display_name = "Extra Sun Pieces"
    range_start = 0
    range_end = 20
    default = 0

class ExtraEarth(Range):
    display_name = "Extra Earth Pieces"
    range_start = 0
    range_end = 20
    default = 0

class ExtraHearts(Range):
    display_name = "Extra Heart Pieces"
    range_start = 0
    range_end = 10
    default = 0

class ExtraLightning(Range):
    display_name = "Extra Lightning Pieces"
    range_start = 0
    range_end = 20
    default = 0

class ExtraRainbows(Range):
    display_name = "Extra Rainbow Pieces"
    range_start = 0
    range_end = 10
    default = 0

@dataclass
class BombermanLand2Options(PerGameCommonOptions):
    high_scores: HighScores
    require_final_boss: RequireFinalBoss
    location_checks: LocationChecks
    extra_stars: ExtraStars
    extra_moons: ExtraMoons
    extra_suns: ExtraSuns
    extra_earth: ExtraEarth
    extra_hearts: ExtraHearts
    extra_lightning: ExtraLightning
    extra_rainbows: ExtraRainbows