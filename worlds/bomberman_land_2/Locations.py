from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import Items

if TYPE_CHECKING:
    from .world import BombermanLand2World


LOCATION_NAME_TO_ID = {
    "Jumping Rope": 1,
    "Unravel Revel": 2,
    "Acrobat Wheel": 3,
    "Unicycle Tilt": 4,
    "Carpet Ride": 5,
    "Shoot 'Em Up": 6,
    "Where'd It Go?": 7,
    "Skipping Stones": 8,
    "Bending Spoons": 9,
    "Puppet Master": 10,
    "Draw the Line": 11,
    "Soccer Striker": 12,
    "Slingshot Fling": 13,
    "Riding the Rails": 14,
    "Rafter Swing": 15,
    "Beyond Compare": 16,
    "Pogo Jumper": 17,
    "Count 'Em Up": 18,
    "Out of Sorts": 19,
    "Blown Fuse": 20,
    "Grid Riddle": 21,
    "You're the One": 22,
    "Dicey Ice": 23,
    "Up the Creek": 24,
    "Make it Count": 25,
    "Humpty Bomber": 26,
    "Got the Moves": 27,
    "Think Tank": 28,
    "Smooth Sailing": 29,
    "Seesaw Slider": 30,
    "Bomb Factory": 31,
    "Boom Tunes": 32,
    "Balance or Boom": 33,
    "Leaps and Bombs": 34,
    "Swim or Sink": 35,
    "Don't Fall": 36,
    "Rainin' Bombs": 37,
    "Bomb Throw": 38,
    "Bowling for Bombs": 39,
    "Reel 'Em In": 40,
    "Super Draw the Line": 41,
    "Super Soccer Striker": 42,
    "Super Boom Tunes": 43,
    "Super Ride the Rails": 44,
    "Super Smooth Sailing": 45,

    "Vs Trio Jumping Rope": 101,
    "Vs Zombie Goldies Unravel Revel": 102,
    "Vs Blue Acrobat Wheel": 103,
    "Vs Black Shoot 'Em Up": 106,
    "Vs Green Where'd It Go?": 107,
    "Vs Gold Bending Spoons": 109,
    "2V2 Slingshot Fling": 113,
    "Vs Goldies Pogo Jumper": 117,
    "Vs Black You're the One": 122,
    "Vs Goldies Dicey Ice": 123,
    "Vs Green and Blue Up the Creek": 124,
    "Vs Aqua and Pink Got the Moves": 127,
    "Vs Zombie Black and Girl Think Tank": 128,





    "Star Bomber's Blessing": 200,
    "Star Castle A Chest 1": 201,
    "Star Castle A Chest 2": 202,
    "Star Castle A Chest 3": 203, #STAR AAB
    "Star Castle A Chest 4": 204, #STAR AAB

    "Minecart Track Chest 1": 205,
    "Minecart Track Chest 2": 206,
    "Minecart Track Chest 3": 207,
    "Minecart Track Chest 4": 208,
    "Minecart Track Chest 5": 209,

    "Boat - 20 Star Marks": 210,
    "Boat - 35 Star Marks": 211,
    "Boat - 50 Star Marks": 212,

    "Tightrope Show": 213,
    "Bomberhouse Moon": 214,
    "Bomberhouse Vs Queen": 215,

    "Circus B Chest 1": 216,
    "Circus B Chest 2": 217,

    "Graveyard Puzzle": 218,
    "All Ninja Bombers Found": 219,
    "Win Mummy Bomber's Game": 220,

    "Pickup the Sage's Borrowed Hat": 221,

    "Rescue Mini Bomber": 222,
    "Earth C Chest 1": 223,
    "Earth C Chest 2": 224,

    "Earth D Chest 1": 225,
    "Earth D Chest 2": 226,
    "Draco Bomber at Peace": 227,

    "Find Evil Key": 228,

    "Evil Palace A Chest": 229,

    "Bomberhouse Final Showdown": 230,
    "Evil Palace D Chest": 231,

    "Moon B Chest": 232,

    "Lightning Piece Moon": 233,
    "Win Basketball Competition": 234,
    "Minecart Ticket Bought": 235,

    "Moon C Chest": 236,
    "Fortune Token Moon": 237,

    "Moon E Chest": 238,
    "Deliver the Sage's Borrowed Hat": 239,

    "Jack's Horse Returned": 240,
    "Star B Shakeable Tree": 241,
    "Lightning Piece Star": 242,
    "Worn Broom Bought": 243,
    "Win Soccer Competition": 244,
    "Bomberhouse Star": 245,
    "Bomberhouse Vs Jack": 246,
    "Fortune Token Star": 247,

    "Star C Buried Chest": 248,
    "Buried Aqua Bomb": 249,

    "Star Castle D Capsule 1": 250,
    "Star Castle D Capsule 2": 251,
    "Star Castle D Capsule 3": 252,
    "Star Castle D Capsule 4": 253,
    "Star Castle D Capsule 5": 254,

    "Star D Chest 1": 255,
    "Star D Chest 2": 256,

    "Boat Ticket Bought": 257,

    "Sun A Shakeable Tree With Loot 1": 258,
    "Sun A Shakeable Tree With Loot 2": 259,
    "Sun A Chest": 260,

    "Tall Basketball Hoop": 261,
    "Sun B Buried Chest": 262,
    "Win Fishing Competition": 263,
    "Fortune Token Sun": 264,

    "Win Sumo Competition": 265,
    "Lightning Piece Sun": 266,
    "Win Cosplay Contest Reward 1": 267,
    "Win Cosplay Contest Reward 2": 268,

    "Bomberhouse Sun": 269,
    "Bomberhouse Vs Ace": 270,

    "Aqua Skipping Stones/Pink Puppet Master": 271,
    "Aqua Unicycle Tilt/Pink Beyond Compare": 272,
    "Aqua Bomb Factory/Pink Humpty Bomber": 273,
    "Aqua Circus Show/Pink Praying": 274,
    "Aqua Thief Bomber/Pink Dance Performance": 275,
    "Save Pink/Save Aqua": 276,



    "Cavern Stamp": 277,
    "Palace Stamp": 278,
    "Castle Stamp": 279,
    "Vortex Stamp": 280,
    "Waterfall Stamp": 281,
    "Cliff Stamp": 282,
    "Tent Stamp": 283,
    "Ocean Stamp": 284,
    "Tower Stamp": 285,
    "Graveyard Stamp": 286,
    "All Stamps Collected and Turn in Found": 287,

    "Jumping Rope High Score": 301,
    "Unravel Revel High Score": 302,
    "Acrobat Wheel High Score": 303,
    "Unicycle Tilt High Score": 304,
    "Carpet Ride High Score": 305,
    "Shoot 'Em Up High Score": 306,
    "Where'd It Go? High Score": 307,
    "Skipping Stones High Score": 308,
    "Bending Spoons High Score": 309,
    "Puppet Master High Score": 310,
    "Draw the Line High Score": 311,
    "Soccer Striker High Score": 312,
    "Slingshot Fling High Score": 313,
    "Riding the Rails High Score": 314,
    "Rafter Swing High Score": 315,
    "Beyond Compare High Score": 316,
    "Pogo Jumper High Score": 317,
    "Count 'Em Up High Score": 318,
    "Out of Sorts High Score": 319,
    "Blown Fuse High Score": 320,
    "Grid Riddle High Score": 321,
    "You're the One High Score": 322,
    "Dicey Ice High Score": 323,
    "Up the Creek High Score": 324,
    "Make it Count High Score": 325,
    "Humpty Bomber High Score": 326,
    "Got the Moves High Score": 327,
    "Think Tank High Score": 328,
    "Smooth Sailing High Score": 329,
    "Seesaw Slider High Score": 330,
    "Bomb Factory High Score": 331,
    "Boom Tunes High Score": 332,
    "Balance or Boom High Score": 333,
    "Leaps and Bombs High Score": 334,
    "Swim or Sink High Score": 335,
    "Don't Fall High Score": 336,
    "Rainin' Bombs High Score": 337,
    "Bomb Throw High Score": 338,
    "Bowling for Bombs High Score": 339,
    "Reel 'Em In High Score": 340,
    "Super Draw the Line High Score": 341,
    "Super Soccer Striker High Score": 342,
    "Super Boom Tunes High Score": 343,
    "Super Ride the Rails High Score": 344,
    "Super Smooth Sailing High Score": 345,

    "Star Castle B Discovered": 400,
    "Star Castle C Discovered": 401,
    "Star Castle D Discovered": 402,
    "Star A Discovered": 403,
    "Star B Discovered": 404,
    "Star C Discovered": 405,
    "Star D Discovered": 406,
    "Moon A Discovered": 407,
    "Moon B Discovered": 408,
    "Moon C Discovered": 409,
    "Moon D Discovered": 410,
    "Moon E Discovered": 411,
    "Moon Circus A Discovered": 412,
    "Moon Circus B Discovered": 413,
    "Moon Circus C Discovered": 414,
    "Sun A Discovered": 415,
    "Sun B Discovered": 416,
    "Sun C Discovered": 417,
    "Sun D Discovered": 418,
    "Sun Tower A Discovered": 419,
    "Sun Tower B Discovered": 420,
    "Sun Tower C Discovered": 421,
    "Sun Tower D Discovered": 422,
    "Earth A Discovered": 423,
    "Earth B Discovered": 424,
    "Earth C Discovered": 425,
    "Earth D Discovered": 426,
    "Evil Palace A Discovered": 427,
    "Evil Palace B Discovered": 428,
    "Evil Palace C Discovered": 429,
    "Evil Palace D Discovered": 430,


}


class BombermanLand2Location(Location):
    game = "Bomberman Land Touch! 2"


def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}



def create_all_locations(world: BombermanLand2World) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: BombermanLand2World) -> None:
    star_castle_a_stage = world.get_region("Star Castle A Stage")
    star_aab = world.get_region("Star AAB")
    star_c = world.get_region("Star C")
    star_castle_b = world.get_region("Star Castle B")
    star_castle_d = world.get_region("Star Castle D")
    star_castle_c = world.get_region("Star Castle C")
    star_d = world.get_region("Star D")
    evil_key_room = world.get_region("Evil Key Room")
    moon_a = world.get_region("Moon A")
    moon_c_back = world.get_region("Moon C Back")
    moon_c_front = world.get_region("Moon C Front")
    moon_d = world.get_region("Moon D")
    moon_b_front = world.get_region("Moon B Front")
    moon_b_back = world.get_region("Moon B Back")
    moon_e = world.get_region("Moon E")
    circus_a = world.get_region("Circus A")
    circus_b = world.get_region("Circus B")
    sun_a = world.get_region("Sun A")
    sun_a_north = world.get_region("Sun A North")
    sun_b = world.get_region("Sun B")
    minecart = world.get_region("Minecart")
    boat = world.get_region("Boat")
    sun_tower_a = world.get_region("Sun Tower A")
    sun_tower_b = world.get_region("Sun Tower B")
    sun_tower_c = world.get_region("Sun Tower C")
    sun_tower_d = world.get_region("Sun Tower D")
    earth_a = world.get_region("Earth A")
    evil_palace_a_front = world.get_region("Evil Palace A Front")
    earth_b = world.get_region("Earth B")
    earth_d = world.get_region("Earth D")
    earth_c = world.get_region("Earth C")
    evil_palace_a_back = world.get_region("Evil Palace A Back")
    evil_palace_b = world.get_region("Evil Palace B")
    evil_palace_exit = world.get_region("Evil Palace Exit")
    evil_palace_c = world.get_region("Evil Palace C")
    evil_palace_d = world.get_region("Evil Palace D")
    heart_1 = world.get_region("Heart 1")
    heart_2 = world.get_region("Heart 2")
    heart_3 = world.get_region("Heart 3")
    heart_4 = world.get_region("Heart 4")
    heart_5 = world.get_region("Heart 5")

    star_castle_a_stage_locations = get_location_names_with_ids(["Jumping Rope", "Bending Spoons", "Vs Trio Jumping Rope", "Vs Gold Bending Spoons", "Star Bomber's Blessing", "Star Castle A Chest 1", "Star Castle A Chest 2"])
    star_castle_a_stage.add_locations(star_castle_a_stage_locations, BombermanLand2Location)

    star_aab_locations = get_location_names_with_ids(["Acrobat Wheel", "Vs Blue Acrobat Wheel", "Star Castle A Chest 3", "Star Castle A Chest 4", "Jack's Horse Returned", "Star B Shakeable Tree", "Lightning Piece Star", "Worn Broom Bought", "Win Soccer Competition", "Bomberhouse Star", "Bomberhouse Vs Jack", "Fortune Token Star", "Carpet Ride", "Castle Stamp"])
    star_aab.add_locations(star_aab_locations,BombermanLand2Location)

    star_c_locations = get_location_names_with_ids(["Shoot 'Em Up", "Skipping Stones", "Reel 'Em In", "Vs Black Shoot 'Em Up", "Star C Buried Chest", "Buried Aqua Bomb"])
    star_c.add_locations(star_c_locations,BombermanLand2Location)

    star_castle_b_locations = get_location_names_with_ids(["Where'd It Go?", "Puppet Master", "Vs Green Where'd It Go?"])
    star_castle_b.add_locations(star_castle_b_locations, BombermanLand2Location)

    star_castle_d_locations = get_location_names_with_ids(["Star Castle D Capsule 1", "Star Castle D Capsule 2", "Star Castle D Capsule 3", "Star Castle D Capsule 4", "Star Castle D Capsule 5"])
    star_castle_d.add_locations(star_castle_d_locations, BombermanLand2Location)

    star_castle_c_locations = get_location_names_with_ids(["Draw the Line", "Bowling for Bombs"])
    star_castle_c.add_locations(star_castle_c_locations, BombermanLand2Location)

    star_d_locations = get_location_names_with_ids(["Star D Chest 1", "Star D Chest 2", "Vortex Stamp", "Save Pink/Save Aqua"])
    star_d.add_locations(star_d_locations, BombermanLand2Location)

    evil_key_room_locations = get_location_names_with_ids(["Find Evil Key"])
    evil_key_room.add_locations(evil_key_room_locations, BombermanLand2Location)

    moon_a_locations = get_location_names_with_ids(["Moon B Chest", "Lightning Piece Moon", "Win Basketball Competition", "Minecart Ticket Bought"])
    moon_a.add_locations(moon_a_locations, BombermanLand2Location)

    moon_c_back_locations = get_location_names_with_ids(["Moon C Chest", "Fortune Token Moon", "Waterfall Stamp"])
    moon_c_back.add_locations(moon_c_back_locations, BombermanLand2Location)

    moon_c_front_locations = get_location_names_with_ids(["Soccer Striker", "Up the Creek", "Vs Green and Blue Up the Creek"])
    moon_c_front.add_locations(moon_c_front_locations, BombermanLand2Location)

    moon_d_locations = get_location_names_with_ids(["Slingshot Fling", "2V2 Slingshot Fling", "Cliff Stamp"])
    moon_d.add_locations(moon_d_locations, BombermanLand2Location)

    moon_b_front_locations = get_location_names_with_ids(["Unicycle Tilt"])
    moon_b_front.add_locations(moon_b_front_locations, BombermanLand2Location)

    moon_b_back_locations = get_location_names_with_ids(["Dicey Ice", "Rainin' Bombs", "Vs Goldies Dicey Ice"])
    moon_b_back.add_locations(moon_b_back_locations, BombermanLand2Location)

    moon_e_locations = get_location_names_with_ids(["Riding the Rails", "Bomb Throw", "Moon E Chest", "Deliver the Sage's Borrowed Hat"])
    moon_e.add_locations(moon_e_locations, BombermanLand2Location)

    circus_a_locations = get_location_names_with_ids(["Beyond Compare", "Tightrope Show", "Bomberhouse Moon", "Bomberhouse Vs Queen", "Tent Stamp"])
    circus_a.add_locations(circus_a_locations, BombermanLand2Location)

    circus_b_locations = get_location_names_with_ids(["Rafter Swing", "Don't Fall", "Circus B Chest 1", "Circus B Chest 2"])
    circus_b.add_locations(circus_b_locations, BombermanLand2Location)

    sun_a_locations = get_location_names_with_ids(["Boat Ticket Bought"])
    sun_a.add_locations(sun_a_locations, BombermanLand2Location)

    sun_a_north_locations = get_location_names_with_ids(["Pogo Jumper", "Got the Moves", "Leaps and Bombs", "Vs Goldies Pogo Jumper", "Vs Aqua and Pink Got the Moves", "Sun A Shakeable Tree With Loot 1", "Sun A Shakeable Tree With Loot 2", "Sun A Chest"])
    sun_a_north.add_locations(sun_a_north_locations, BombermanLand2Location)

    sun_b_locations = get_location_names_with_ids(["Smooth Sailing", "Swim or Sink", "Tall Basketball Hoop", "Sun B Buried Chest", "Win Fishing Competition", "Fortune Token Sun", "Ocean Stamp"])
    sun_b.add_locations(sun_b_locations, BombermanLand2Location)

    minecart_locations = get_location_names_with_ids(["Minecart Track Chest 1", "Minecart Track Chest 2", "Minecart Track Chest 3", "Minecart Track Chest 4", "Minecart Track Chest 5"])
    minecart.add_locations(minecart_locations, BombermanLand2Location)

    boat_locations = get_location_names_with_ids(["Boat - 20 Star Marks","Boat - 35 Star Marks","Boat - 50 Star Marks"])
    boat.add_locations(boat_locations, BombermanLand2Location)

    sun_tower_a_locations = get_location_names_with_ids(["Count 'Em Up", "Out of Sorts", "Win Sumo Competition", "Lightning Piece Sun", "Win Cosplay Contest Reward 1", "Win Cosplay Contest Reward 2"])
    sun_tower_a.add_locations(sun_tower_a_locations, BombermanLand2Location)

    sun_tower_b_locations = get_location_names_with_ids(["Grid Riddle", "Humpty Bomber"])
    sun_tower_b.add_locations(sun_tower_b_locations, BombermanLand2Location)

    sun_tower_c_locations = get_location_names_with_ids(["Bomb Factory", "Balance or Boom", "Tower Stamp"])
    sun_tower_c.add_locations(sun_tower_c_locations, BombermanLand2Location)

    sun_tower_d_locations = get_location_names_with_ids(["Bomberhouse Sun", "Bomberhouse Vs Ace"])
    sun_tower_d.add_locations(sun_tower_d_locations, BombermanLand2Location)

    earth_a_locations = get_location_names_with_ids(["Unravel Revel", "Think Tank", "Boom Tunes", "Vs Zombie Goldies Unravel Revel", "Vs Zombie Black and Girl Think Tank", "Graveyard Puzzle", "All Ninja Bombers Found", "Win Mummy Bomber's Game", "Graveyard Stamp"])
    earth_a.add_locations(earth_a_locations, BombermanLand2Location)

    evil_palace_a_front_locations = get_location_names_with_ids(["Evil Palace A Chest", "Palace Stamp"])
    evil_palace_a_front.add_locations(evil_palace_a_front_locations, BombermanLand2Location)

    earth_b_locations = get_location_names_with_ids(["Make it Count", "Seesaw Slider", "Pickup the Sage's Borrowed Hat", "All Stamps Collected and Turn in Found"])
    earth_b.add_locations(earth_b_locations, BombermanLand2Location)

    earth_d_locations = get_location_names_with_ids(["Earth D Chest 1", "Earth D Chest 2", "Draco Bomber at Peace", "Cavern Stamp"])
    earth_d.add_locations(earth_d_locations, BombermanLand2Location)

    earth_c_locations = get_location_names_with_ids(["Blown Fuse", "You're the One", "Vs Black You're the One", "Rescue Mini Bomber", "Earth C Chest 1", "Earth C Chest 2"])
    earth_c.add_locations(earth_c_locations, BombermanLand2Location)

    evil_palace_a_back_locations = get_location_names_with_ids([])
    evil_palace_a_back.add_locations(evil_palace_a_back_locations, BombermanLand2Location)

    evil_palace_b_locations = get_location_names_with_ids([])
    evil_palace_b.add_locations(evil_palace_b_locations, BombermanLand2Location)

    evil_palace_exit_locations = get_location_names_with_ids([])
    evil_palace_exit.add_locations(evil_palace_exit_locations, BombermanLand2Location)

    evil_palace_c_locations = get_location_names_with_ids(["Super Draw the Line", "Super Soccer Striker", "Super Boom Tunes", "Super Ride the Rails", "Super Smooth Sailing"])
    evil_palace_c.add_locations(evil_palace_c_locations, BombermanLand2Location)

    evil_palace_d_locations = get_location_names_with_ids(["Evil Palace D Chest"])
    evil_palace_d.add_locations(evil_palace_d_locations, BombermanLand2Location)

    heart_1_locations = get_location_names_with_ids(["Aqua Skipping Stones/Pink Puppet Master"])
    heart_1.add_locations(heart_1_locations, BombermanLand2Location)

    heart_2_locations = get_location_names_with_ids(["Aqua Unicycle Tilt/Pink Beyond Compare"])
    heart_2.add_locations(heart_2_locations, BombermanLand2Location)

    heart_3_locations = get_location_names_with_ids(["Aqua Bomb Factory/Pink Humpty Bomber"])
    heart_3.add_locations(heart_3_locations, BombermanLand2Location)

    heart_4_locations = get_location_names_with_ids(["Aqua Circus Show/Pink Praying"])
    heart_4.add_locations(heart_4_locations, BombermanLand2Location)

    heart_5_locations = get_location_names_with_ids(["Aqua Thief Bomber/Pink Dance Performance"])
    heart_5.add_locations(heart_5_locations, BombermanLand2Location)

    if not world.options.require_final_boss:
        evil_palace_d_locations = get_location_names_with_ids(["Bomberhouse Final Showdown"])
        evil_palace_d.add_locations(evil_palace_d_locations, BombermanLand2Location)


    if world.options.high_scores:
        star_castle_a_stage_locations = get_location_names_with_ids(["Jumping Rope High Score", "Bending Spoons High Score"])
        star_castle_a_stage.add_locations(star_castle_a_stage_locations, BombermanLand2Location)

        star_aab_locations = get_location_names_with_ids(["Acrobat Wheel High Score", "Carpet Ride High Score"])
        star_aab.add_locations(star_aab_locations, BombermanLand2Location)

        star_c_locations = get_location_names_with_ids(["Shoot 'Em Up High Score", "Skipping Stones High Score", "Reel 'Em In High Score"])
        star_c.add_locations(star_c_locations, BombermanLand2Location)

        star_castle_b_locations = get_location_names_with_ids(["Where'd It Go? High Score", "Puppet Master High Score"])
        star_castle_b.add_locations(star_castle_b_locations, BombermanLand2Location)

        star_castle_c_locations = get_location_names_with_ids(["Draw the Line High Score", "Bowling for Bombs High Score"])
        star_castle_c.add_locations(star_castle_c_locations, BombermanLand2Location)

        moon_c_front_locations = get_location_names_with_ids(["Soccer Striker High Score", "Up the Creek High Score"])
        moon_c_front.add_locations(moon_c_front_locations, BombermanLand2Location)

        moon_d_locations = get_location_names_with_ids(["Slingshot Fling High Score"])
        moon_d.add_locations(moon_d_locations, BombermanLand2Location)

        moon_b_front_locations = get_location_names_with_ids(["Unicycle Tilt High Score"])
        moon_b_front.add_locations(moon_b_front_locations, BombermanLand2Location)

        moon_b_back_locations = get_location_names_with_ids(["Dicey Ice High Score", "Rainin' Bombs High Score"])
        moon_b_back.add_locations(moon_b_back_locations, BombermanLand2Location)

        moon_e_locations = get_location_names_with_ids(["Riding the Rails High Score", "Bomb Throw High Score"])
        moon_e.add_locations(moon_e_locations, BombermanLand2Location)

        circus_a_locations = get_location_names_with_ids(["Beyond Compare High Score"])
        circus_a.add_locations(circus_a_locations, BombermanLand2Location)

        circus_b_locations = get_location_names_with_ids(["Rafter Swing High Score", "Don't Fall High Score"])
        circus_b.add_locations(circus_b_locations, BombermanLand2Location)

        sun_a_north_locations = get_location_names_with_ids(["Pogo Jumper High Score", "Got the Moves High Score", "Leaps and Bombs High Score"])
        sun_a_north.add_locations(sun_a_north_locations, BombermanLand2Location)

        sun_b_locations = get_location_names_with_ids(["Smooth Sailing High Score", "Swim or Sink High Score"])
        sun_b.add_locations(sun_b_locations, BombermanLand2Location)

        sun_tower_a_locations = get_location_names_with_ids(["Count 'Em Up High Score", "Out of Sorts High Score"])
        sun_tower_a.add_locations(sun_tower_a_locations, BombermanLand2Location)

        sun_tower_b_locations = get_location_names_with_ids(["Grid Riddle High Score", "Humpty Bomber High Score"])
        sun_tower_b.add_locations(sun_tower_b_locations, BombermanLand2Location)

        sun_tower_c_locations = get_location_names_with_ids(["Bomb Factory High Score", "Balance or Boom High Score"])
        sun_tower_c.add_locations(sun_tower_c_locations, BombermanLand2Location)

        earth_a_locations = get_location_names_with_ids(["Unravel Revel High Score", "Think Tank High Score", "Boom Tunes High Score"])
        earth_a.add_locations(earth_a_locations, BombermanLand2Location)

        earth_b_locations = get_location_names_with_ids(["Make it Count High Score", "Seesaw Slider High Score"])
        earth_b.add_locations(earth_b_locations, BombermanLand2Location)

        earth_c_locations = get_location_names_with_ids(["Blown Fuse High Score", "You're the One High Score"])
        earth_c.add_locations(earth_c_locations, BombermanLand2Location)

        evil_palace_c_locations = get_location_names_with_ids(["Super Draw the Line High Score", "Super Soccer Striker High Score", "Super Boom Tunes High Score", "Super Ride the Rails High Score", "Super Smooth Sailing High Score"])
        evil_palace_c.add_locations(evil_palace_c_locations, BombermanLand2Location)

    if world.options.location_checks:
        star_aab_locations = get_location_names_with_ids(["Star A Discovered", "Star B Discovered"])
        star_aab.add_locations(star_aab_locations, BombermanLand2Location)

        star_c_locations = get_location_names_with_ids(["Star C Discovered"])
        star_c.add_locations(star_c_locations, BombermanLand2Location)

        star_castle_b_locations = get_location_names_with_ids(["Star Castle B Discovered"])
        star_castle_b.add_locations(star_castle_b_locations, BombermanLand2Location)

        star_castle_d_locations = get_location_names_with_ids(["Star Castle D Discovered"])
        star_castle_d.add_locations(star_castle_d_locations, BombermanLand2Location)

        star_castle_c_locations = get_location_names_with_ids(["Star Castle C Discovered"])
        star_castle_c.add_locations(star_castle_c_locations, BombermanLand2Location)

        star_d_locations = get_location_names_with_ids(["Star D Discovered"])
        star_d.add_locations(star_d_locations, BombermanLand2Location)

        evil_key_room_locations = get_location_names_with_ids(["Moon Circus C Discovered"])
        evil_key_room.add_locations(evil_key_room_locations, BombermanLand2Location)

        moon_a_locations = get_location_names_with_ids(["Moon A Discovered", "Moon C Discovered", "Moon B Discovered"])
        moon_a.add_locations(moon_a_locations, BombermanLand2Location)

        moon_d_locations = get_location_names_with_ids(["Moon D Discovered"])
        moon_d.add_locations(moon_d_locations, BombermanLand2Location)

        moon_e_locations = get_location_names_with_ids(["Moon E Discovered"])
        moon_e.add_locations(moon_e_locations, BombermanLand2Location)

        circus_a_locations = get_location_names_with_ids(["Moon Circus A Discovered"])
        circus_a.add_locations(circus_a_locations, BombermanLand2Location)

        circus_b_locations = get_location_names_with_ids(["Moon Circus B Discovered"])
        circus_b.add_locations(circus_b_locations, BombermanLand2Location)

        sun_a_locations = get_location_names_with_ids(["Sun A Discovered"])
        sun_a.add_locations(sun_a_locations, BombermanLand2Location)

        sun_b_locations = get_location_names_with_ids(["Sun B Discovered"])
        sun_b.add_locations(sun_b_locations, BombermanLand2Location)

        minecart_locations = get_location_names_with_ids(["Sun D Discovered"])
        minecart.add_locations(minecart_locations, BombermanLand2Location)

        boat_locations = get_location_names_with_ids(["Sun C Discovered"])
        boat.add_locations(boat_locations, BombermanLand2Location)

        sun_tower_a_locations = get_location_names_with_ids(["Sun Tower A Discovered"])
        sun_tower_a.add_locations(sun_tower_a_locations, BombermanLand2Location)

        sun_tower_d_locations = get_location_names_with_ids(["Sun Tower B Discovered", "Sun Tower C Discovered", "Sun Tower D Discovered"])
        sun_tower_d.add_locations(sun_tower_d_locations, BombermanLand2Location)

        earth_a_locations = get_location_names_with_ids(["Earth A Discovered"])
        earth_a.add_locations(earth_a_locations, BombermanLand2Location)

        evil_palace_a_front_locations = get_location_names_with_ids(["Evil Palace A Discovered"])
        evil_palace_a_front.add_locations(evil_palace_a_front_locations, BombermanLand2Location)

        earth_b_locations = get_location_names_with_ids(["Earth B Discovered"])
        earth_b.add_locations(earth_b_locations, BombermanLand2Location)

        earth_d_locations = get_location_names_with_ids(["Earth D Discovered"])
        earth_d.add_locations(earth_d_locations, BombermanLand2Location)

        earth_c_locations = get_location_names_with_ids(["Earth C Discovered"])
        earth_c.add_locations(earth_c_locations, BombermanLand2Location)

        evil_palace_b_locations = get_location_names_with_ids(["Evil Palace B Discovered"])
        evil_palace_b.add_locations(evil_palace_b_locations, BombermanLand2Location)

        evil_palace_c_locations = get_location_names_with_ids(["Evil Palace C Discovered"])
        evil_palace_c.add_locations(evil_palace_c_locations, BombermanLand2Location)

        evil_palace_d_locations = get_location_names_with_ids(["Evil Palace D Discovered"])
        evil_palace_d.add_locations(evil_palace_d_locations, BombermanLand2Location)

def create_events(world: BombermanLand2World) -> None:
    star_c = world.get_region("Star C")
    star_c.add_event(
        "Aqua Helped", "Aqua Moved", location_type=BombermanLand2Location, item_type=Items.BombermanLand2Item
    )
    evil_palace_exit_c = world.get_region("Evil Palace Exit")
    evil_palace_exit_c.add_event(
        "Peace to the World", "Victory", location_type=BombermanLand2Location, item_type=Items.BombermanLand2Item
    )