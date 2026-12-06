from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import BombermanLand2World


ITEM_NAME_TO_ID = {
    "Star Piece": 1,
    "Moon Piece": 2,
    "Sun Piece": 3,
    "Earth Piece": 4,
    "Heart Piece": 5,
    "Rainbow Piece": 6,
    "Lightning Piece": 7,
    "Token": 8,
    "Triple Token": 9,

    "Basketball Bomb": 10,
    "Pot Bomb": 11,
    "Fossil Bomb": 12,
    "Magnet Bomb": 13,
    "Aqua Bomb": 14,
    "Ruby Bomb": 15,
    "Minecart Ticket": 16,
    "Boat Ticket": 17,
    "Fishing Rod": 18,
    "Inner Tube": 19,
    "Progressive Broom": 20,
    "Throwing Star": 21,
    #progressive broom again
    #progressive broom again
    "Regular Bomb": 24,
    "Soccer Bomb": 25,
    "Star Hat": 26,
    "Evil Hat": 27,
    "Flute": 28,
    "Pumpkin Helm": 29,
    #gap for circus queen hat
    "Sage Hat": 31,
    "Star Cape": 32,
    "Evil Cape": 33,

    "Star/Moon/Sun Piece Trio":40,
    "Star/Moon Piece Duo":41,
    "Star Piece Trio":42,
    "Moon Piece Trio":43,
    "Sun Piece Trio":44,

    "Star Bomber's Blessing": 50,

    "Forest Key": 60,
    "Flame Key": 61,
    "Light/Spring Key": 62,
    "Evil Key": 63,

    "Nothing": 70,
    "Cannon Open": 71,

    "Cavern Stamp Ink": 80,
    "Palace Stamp Ink": 81,
    "Castle Stamp Ink": 82,
    "Vortex Stamp Ink": 83,
    "Waterfall Stamp Ink": 84,
    "Cliff Stamp Ink": 85,
    "Tent Stamp Ink": 86,
    "Ocean Stamp Ink": 87,
    "Tower Stamp Ink": 88,
    "Graveyard Stamp Ink": 89,

}



DEFAULT_ITEM_CLASSIFICATIONS = {
    "Star Piece": ItemClassification.progression,
    "Moon Piece": ItemClassification.progression,
    "Sun Piece": ItemClassification.progression,
    "Earth Piece": ItemClassification.progression,
    "Heart Piece": ItemClassification.progression,
    "Rainbow Piece": ItemClassification.progression,
    "Lightning Piece": ItemClassification.progression,

    "Star/Moon/Sun Piece Trio":ItemClassification.progression,
    "Star/Moon Piece Duo":ItemClassification.progression,
    "Star Piece Trio":ItemClassification.progression,
    "Moon Piece Trio":ItemClassification.progression,
    "Sun Piece Trio":ItemClassification.progression,

    "Token": ItemClassification.filler,
    "Triple Token": ItemClassification.filler,

    "Basketball Bomb": ItemClassification.progression,
    "Pot Bomb": ItemClassification.progression,
    "Fossil Bomb": ItemClassification.progression,
    "Magnet Bomb": ItemClassification.progression,
    "Aqua Bomb": ItemClassification.progression,
    "Ruby Bomb": ItemClassification.progression,
    "Minecart Ticket": ItemClassification.progression,
    "Boat Ticket": ItemClassification.progression,
    "Fishing Rod": ItemClassification.progression,
    "Inner Tube": ItemClassification.progression,
    "Progressive Broom": ItemClassification.progression,
    "Throwing Star": ItemClassification.progression,
    "Regular Bomb": ItemClassification.progression,
    "Soccer Bomb": ItemClassification.progression,
    "Star Hat": ItemClassification.progression,
    "Evil Hat": ItemClassification.progression,
    "Flute": ItemClassification.progression,
    "Pumpkin Helm": ItemClassification.progression,
    "Sage Hat": ItemClassification.progression,
    "Star Cape": ItemClassification.progression,
    "Evil Cape": ItemClassification.progression,

    "Star Bomber's Blessing": ItemClassification.progression,

    "Forest Key": ItemClassification.progression,
    "Flame Key": ItemClassification.progression,
    "Light/Spring Key": ItemClassification.progression,
    "Evil Key": ItemClassification.progression,

    "Nothing": ItemClassification.trap,
    "Cannon Open": ItemClassification.progression,

    "Cavern Stamp Ink": ItemClassification.progression,
    "Palace Stamp Ink": ItemClassification.progression,
    "Castle Stamp Ink": ItemClassification.progression,
    "Vortex Stamp Ink": ItemClassification.progression,
    "Waterfall Stamp Ink": ItemClassification.progression,
    "Cliff Stamp Ink": ItemClassification.progression,
    "Tent Stamp Ink": ItemClassification.progression,
    "Ocean Stamp Ink": ItemClassification.progression,
    "Tower Stamp Ink": ItemClassification.progression,
    "Graveyard Stamp Ink": ItemClassification.progression,

}


class BombermanLand2Item(Item):
    game = "Bomberman Land Touch! 2"



def get_random_filler_item_name(world: BombermanLand2World) -> str:
    return "Token"


def create_item_with_correct_classification(world: BombermanLand2World, name: str) -> BombermanLand2Item:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]
    if name == "Triple Token" and world.options.high_scores:
        classification = ItemClassification.progression
    return BombermanLand2Item(name,classification,ITEM_NAME_TO_ID[name],world.player)

def create_all_items(world: BombermanLand2World) -> None:
    itempool: list[Item] = [
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"),
        world.create_item("Star Piece"), #13 star pieces
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"),
        world.create_item("Moon Piece"), #13 moon pieces
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"),
        world.create_item("Sun Piece"), #14 sun pieces
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"),
        world.create_item("Earth Piece"), #20 earth pieces
        world.create_item("Heart Piece"),
        world.create_item("Heart Piece"),
        world.create_item("Heart Piece"),
        world.create_item("Heart Piece"),
        world.create_item("Heart Piece"), #5 Heart Pieces
        world.create_item("Rainbow Piece"),
        world.create_item("Rainbow Piece"),
        world.create_item("Rainbow Piece"),
        world.create_item("Rainbow Piece"), #4 Rainbow Pieces
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"),
        world.create_item("Lightning Piece"), #10 Lightning Pieces
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"),
        world.create_item("Token"), #16 Tokens
        world.create_item("Triple Token"),
        world.create_item("Triple Token"),
        world.create_item("Triple Token"), #3 Triple Tokens
        world.create_item("Basketball Bomb"),
        world.create_item("Pot Bomb"),
        world.create_item("Fossil Bomb"),
        world.create_item("Magnet Bomb"),
        world.create_item("Aqua Bomb"),
        world.create_item("Ruby Bomb"),
        world.create_item("Minecart Ticket"),
        world.create_item("Boat Ticket"),
        world.create_item("Fishing Rod"),
        world.create_item("Inner Tube"),
        world.create_item("Progressive Broom"),
        world.create_item("Progressive Broom"),
        world.create_item("Throwing Star"),
        world.create_item("Regular Bomb"),
        world.create_item("Soccer Bomb"),
        world.create_item("Star Hat"),
        world.create_item("Evil Hat"),
        world.create_item("Flute"),
        world.create_item("Pumpkin Helm"),
        world.create_item("Sage Hat"),
        world.create_item("Star Cape"),
        world.create_item("Evil Cape"),
        world.create_item("Star/Moon/Sun Piece Trio"),
        world.create_item("Star/Moon/Sun Piece Trio"),
        world.create_item("Star/Moon/Sun Piece Trio"),
        world.create_item("Star/Moon Piece Duo"),
        world.create_item("Star Piece Trio"),
        world.create_item("Moon Piece Trio"),
        world.create_item("Sun Piece Trio"),
        world.create_item("Star Bomber's Blessing"),
        world.create_item("Forest Key"),
        world.create_item("Flame Key"),
        world.create_item("Light/Spring Key"),
        world.create_item("Evil Key"),
        world.create_item("Nothing"),
        world.create_item("Nothing"),
        world.create_item("Cannon Open"),
        world.create_item("Cavern Stamp Ink"),
        world.create_item("Palace Stamp Ink"),
        world.create_item("Castle Stamp Ink"),
        world.create_item("Vortex Stamp Ink"),
        world.create_item("Waterfall Stamp Ink"),
        world.create_item("Cliff Stamp Ink"),
        world.create_item("Tent Stamp Ink"),
        world.create_item("Ocean Stamp Ink"),
        world.create_item("Tower Stamp Ink"),
        world.create_item("Graveyard Stamp Ink"),
    ]

    if world.options.high_scores:
        itempool.append(world.create_item("Triple Token"))
        itempool.append(world.create_item("Triple Token"))
        itempool.append(world.create_item("Triple Token"))
        itempool.append(world.create_item("Triple Token")) #Create 4  more triple tokens. These are now progression items to pay for all tickets.

    total_pieces_to_make = world.options.extra_stars + world.options.extra_moons + world.options.extra_suns + world.options.extra_earth + world.options.extra_hearts + world.options.extra_lightning + world.options.extra_rainbows
    if world.options.high_scores and world.options.location_checks: #should have 45-4+31 = 72 items to add
        if total_pieces_to_make > 72:
            raise ValueError("Too many pieces to make. Maximum extra piece total is 72 for high score + location mode.")
    elif world.options.location_checks: #should have 31 items to add
        if total_pieces_to_make > 31:
            raise ValueError("Too many pieces to make. Maximum extra piece total is 31 for location mode.")
    elif world.options.high_scores: # should have 45-4=41 items to add
        if total_pieces_to_make > 41:
            raise ValueError("Too many pieces to make. Maximum extra piece total is 41 for high score mode.")
    if world.options.high_scores or world.options.location_checks: #now that we are past error handling make all pieces
        for i in range(world.options.extra_stars):
            itempool.append(world.create_item("Star Piece"))
        for i in range(world.options.extra_moons):
            itempool.append(world.create_item("Moon Piece"))
        for i in range(world.options.extra_suns):
            itempool.append(world.create_item("Sun Piece"))
        for i in range(world.options.extra_earth):
            itempool.append(world.create_item("Earth Piece"))
        for i in range(world.options.extra_hearts):
            itempool.append(world.create_item("Heart Piece"))
        for i in range(world.options.extra_lightning):
            itempool.append(world.create_item("Lightning Piece"))
        for i in range(world.options.extra_rainbows):
            itempool.append(world.create_item("Rainbow Piece"))
    if not world.options.require_final_boss:
        itempool.append(world.create_item("Rainbow Piece"))


    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]


    world.multiworld.itempool += itempool