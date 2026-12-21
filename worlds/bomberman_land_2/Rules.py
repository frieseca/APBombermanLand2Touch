from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule, CanReachLocation, CanReachRegion, AtLeast, HasFromList

##from .options import HardMode

if TYPE_CHECKING:
    from .world import BombermanLand2World

HAS_KEY = Has("Key")




def set_all_rules(world: BombermanLand2World) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: BombermanLand2World) -> None:
    star_castle_a_gate = world.get_entrance("Star Castle A Gate")
    star_b_to_c = world.get_entrance("Star B to C")
    star_castle_a_to_b = world.get_entrance("Star Castle A to B")
    star_castle_b_to_d = world.get_entrance("Star Castle B to D")
    star_castle_a_to_c = world.get_entrance("Star Castle A to C")
    star_a_to_d = world.get_entrance("Star A to D")
    star_a_to_moon_a = world.get_entrance("Star A to Moon A")
    moon_a_to_c_back = world.get_entrance("Moon A to C Back")
    moon_a_to_c_front = world.get_entrance("Moon A to C Front")
    moon_a_to_d = world.get_entrance("Moon A to D")
    moon_a_to_b_front = world.get_entrance("Moon A to B Front")
    moon_b_back_to_front = world.get_entrance("Moon B Back to Front")
    moon_d_to_e = world.get_entrance("Moon D to E")
    moon_a_to_circus_a = world.get_entrance("Moon A to Circus A")
    circus_a_to_b = world.get_entrance("Circus A to B")
    circus_a_to_evil_key_room = world.get_entrance("Circus A to Evil Key Room")
    #star_c_to_evil_key_room = world.get_entrance("Star C to Evil Key Room")
    star_a_to_sun_a = world.get_entrance("Star A to Sun A")
    moon_b_front_to_sun_a = world.get_entrance("Moon B Front to Sun A")
    sun_a_to_a_north = world.get_entrance("Sun A to A North")
    sun_a_to_b = world.get_entrance("Sun A to B")
    moon_b_front_to_minecart = world.get_entrance("Moon B Front to Minecart")
    sun_b_to_boat = world.get_entrance("Sun B to Boat")
    sun_a_to_sun_tower_a = world.get_entrance("Sun A to Sun Tower A")
    sun_tower_a_to_b = world.get_entrance("Sun Tower A to B")
    sun_tower_a_to_c = world.get_entrance("Sun Tower A to C")
    sun_tower_a_to_d = world.get_entrance("Sun Tower A to D")
    star_a_to_earth_a = world.get_entrance("Star A to Earth A")
    earth_a_to_evil_palace_a_front = world.get_entrance("Earth A to Evil Palace A Front")
    star_b_to_earth_b = world.get_entrance("Star B to Earth B")
    earth_b_to_d = world.get_entrance("Earth B to D")
    earth_b_to_c = world.get_entrance("Earth B to C")
    star_a_to_evil_palace_a_back = world.get_entrance("Star A to Evil Palace A Back")
    evil_palace_a_back_to_front = world.get_entrance("Evil Palace A Back to Front")
    evil_palace_a_front_to_earth_a = world.get_entrance("Evil Palace A Front to Earth A")
    evil_palace_a_back_to_b = world.get_entrance("Evil Palace A Back to B")
    evil_palace_b_to_exit = world.get_entrance("Evil Palace B to Exit")
    evil_palace_b_to_c = world.get_entrance("Evil Palace B to C")
    star_c_to_heart_1 = world.get_entrance("Star C to Heart 1")
    star_castle_b_to_heart_1 = world.get_entrance("Star Castle B to Heart 1")
    moon_b_front_to_heart_2 = world.get_entrance("Moon B Front to Heart 2")
    circus_a_to_heart_2 = world.get_entrance("Circus A to Heart 2")
    sun_tower_c_to_heart_3 = world.get_entrance("Sun Tower C to Heart 3")
    sun_tower_b_to_heart_3 = world.get_entrance("Sun Tower B to Heart 3")
    circus_a_to_heart_4 = world.get_entrance("Circus A to Heart 4")
    moon_c_front_to_heart_4 = world.get_entrance("Moon C Front to Heart 4")
    sun_b_to_heart_5 = world.get_entrance("Sun B to Heart 5")
    star_castle_a_stage_to_heart_5 = world.get_entrance("Star Castle A Stage to Heart 5")


    star1 = Has("Star Piece")
    world.set_rule(star_castle_a_gate,star1)
    has_bomb = Has("Regular Bomb")
    can_do_soccer = CanReachLocation("Win Soccer Competition")
    world.set_rule(star_b_to_c,has_bomb | can_do_soccer)
    earth3 = Has("Earth Piece", count=3)
    world.set_rule(star_castle_a_to_b,earth3)
    earth6 = Has("Earth Piece", count=6)
    world.set_rule(star_castle_b_to_d,earth6)
    sun5 = Has("Sun Piece", count=5)
    world.set_rule(star_castle_a_to_c,sun5)
    innertube = Has("Inner Tube")
    world.set_rule(star_a_to_d,innertube & (has_bomb | can_do_soccer)) #Bomb is required because otherwise there is potential for softlocks
    star5 = Has("Star Piece", count=5)
    world.set_rule(star_a_to_moon_a,star5)
    moon3 = Has("Moon Piece", count=3)
    world.set_rule(moon_a_to_c_back,moon3)
    aqua_helped = CanReachLocation("Aqua Helped")
    world.set_rule(moon_a_to_c_front,aqua_helped)
    moon1 = Has("Moon Piece")
    world.set_rule(moon_a_to_d,moon1)
    moon5 = Has("Moon Piece", count=5)
    world.set_rule(moon_a_to_b_front,moon5)
    sun1 = Has("Sun Piece")
    world.set_rule(moon_b_back_to_front,sun1)
    earth2 = Has("Earth Piece", count=2)
    world.set_rule(moon_d_to_e,earth2)
    aqua_helped2 = CanReachRegion("Moon C Front")
    moon_d_access = CanReachRegion("Moon D")
    world.set_rule(moon_a_to_circus_a,aqua_helped2 & moon_d_access)
    earth10 = Has("Earth Piece", count=10)
    world.set_rule(circus_a_to_b,earth10)
    light_spring_key = Has("Light/Spring Key")
    #world.set_rule(star_c_to_evil_key_room,light_spring_key) #Removed because you will have access way before this the other path
    world.set_rule(circus_a_to_evil_key_room,light_spring_key)
    cart = Has("Minecart Ticket")
    world.set_rule(moon_b_front_to_sun_a,cart)
    star10 = Has("Star Piece", count=10)
    world.set_rule(star_a_to_sun_a,star10)
    world.set_rule(sun_a_to_a_north,star10)
    world.set_rule(sun_a_to_b,moon5)
    world.set_rule(moon_b_front_to_minecart,cart)
    boat = Has("Boat Ticket")
    world.set_rule(sun_b_to_boat,boat & (has_bomb | can_do_soccer)) #bomb required to prevent softlock
    sun2 = Has("Sun Piece", count=2)
    world.set_rule(sun_a_to_sun_tower_a,sun2 & earth2)
    cannon = Has("Cannon Open")
    world.set_rule(sun_tower_a_to_d,cannon)
    earth5 = Has("Earth Piece", count=5)
    magnet = Has("Magnet Bomb")
    cosplay_done = CanReachLocation("Win Cosplay Contest Reward 1")
    sun_d_access = CanReachRegion("Sun Tower D")
    world.set_rule(sun_tower_a_to_b, earth5 & has_bomb & magnet & cosplay_done & sun_d_access) #needs access to sun D and cosplay contest done
    sun3 = Has("Sun Piece", count=3)
    world.set_rule(sun_tower_a_to_c,sun3 & has_bomb)
    star12 = Has("Star Piece", count=12) #only 13 individual star pieces so 12 plus trio for 15
    star_trio = Has("Star Piece Trio")
    world.set_rule(star_a_to_earth_a,star12 & star_trio)
    fire_key = Has("Flame Key")
    world.set_rule(earth_a_to_evil_palace_a_front,fire_key)
    moon10 = Has("Moon Piece", count=10)
    forest_key = Has("Forest Key")
    world.set_rule(star_b_to_earth_b,forest_key & moon10)
    throwing_star = Has("Throwing Star")
    world.set_rule(earth_b_to_d,throwing_star)
    flute = Has("Flute")
    hat_returned = CanReachLocation("Deliver the Sage's Borrowed Hat")
    world.set_rule(earth_b_to_c,flute & hat_returned)
    blessing = Has("Star Bomber's Blessing")
    broom2 = Has("Progressive Broom", count=2)
    world.set_rule(star_a_to_evil_palace_a_back,blessing & broom2 & fire_key & star_trio & star12)
    world.set_rule(evil_palace_a_back_to_front, forest_key)
    world.set_rule(evil_palace_a_front_to_earth_a,fire_key)
    pot = Has("Pot Bomb")
    evil_key = Has("Evil Key")
    mini_rescue = CanReachLocation("Rescue Mini Bomber")
    world.set_rule(evil_palace_a_back_to_b,pot & forest_key & evil_key & mini_rescue)

    if world.options.require_final_boss:
        lightning10 =Has("Lightning Piece", count=10)
        rainbow4 =Has("Rainbow Piece", count=4)
        world.set_rule(evil_palace_b_to_exit,rainbow4 & lightning10)
    else:
        rainbow5 = Has("Rainbow Piece", count=5)
        world.set_rule(evil_palace_b_to_exit,rainbow5)
    evil_hat = Has("Evil Hat")
    evil_cape = Has("Evil Cape")
    world.set_rule(evil_palace_b_to_c,evil_hat & evil_cape)
    #Heart 1 aqua route Aqua helped x2 and 13 star pieces
    aqua_helped = CanReachLocation("Aqua Helped")
    aqua_helped_2 = CanReachRegion("Moon C Front")
    star13 = Has("Star Piece", count=13)
    world.set_rule(star_c_to_heart_1, star13 & aqua_helped_2)
    #Heart 1 pink route 10 star/sun pieces combined (star castle c to heart 1)
    star_sun_10 = HasFromList("Star Piece", "Sun Piece", count=10)
    world.set_rule(star_castle_b_to_heart_1, star_sun_10)
    #Heart 2 aqua route Aqua helped x2 and 8 moon
    moon8 = Has("Moon Piece", count=8)
    world.set_rule(moon_b_front_to_heart_2, moon8 & aqua_helped_2)
    #Heart 2 pink route 18star/sun
    star_sun_18 = HasFromList("Star Piece", "Sun Piece", count=18)
    world.set_rule(circus_a_to_heart_2, star_sun_18)
    #Heart 3 Aqua route 15 moon x2 helped
    moon13 = Has("Moon Piece", count=13)
    triple_moon = Has("Moon Piece Trio")
    sun_tower_d_access = CanReachRegion("Sun Tower D")
    cosplay_access = CanReachLocation("Win Cosplay Contest Reward 1")
    earth5 = Has("Earth Piece", count=5)
    sun3 = Has("Sun Piece", count=3)
    sun_tower_minigame_safety = sun_tower_d_access & cosplay_access & earth5 & sun3
    world.set_rule(sun_tower_c_to_heart_3, triple_moon & moon13 & aqua_helped_2 & sun_tower_minigame_safety)
    #Heart 3 Pink 29 star/sun
    star_sun_29 = HasFromList("Star Piece", "Sun Piece", "Star/Moon/Sun Piece Trio", "Star Piece Trio", "Sun Piece Trio", count=29)
    world.set_rule(sun_tower_b_to_heart_3, star_sun_29)
    #heart 4 for both is 3 stamps and circus open
    Cavern_Stamp_Access = CanReachLocation("Cavern Stamp")
    Palace_Stamp_Access = CanReachLocation("Palace Stamp")
    Castle_Stamp_Access = CanReachLocation("Castle Stamp")
    Vortex_Stamp_Access = CanReachLocation("Vortex Stamp")
    Waterfall_Stamp_Access = CanReachLocation("Waterfall Stamp")
    Cliff_Stamp_Access = CanReachLocation("Cliff Stamp")
    Tent_Stamp_Access = CanReachLocation("Tent Stamp")
    Ocean_Stamp_Access = CanReachLocation("Ocean Stamp")
    Tower_Stamp_Access = CanReachLocation("Tower Stamp")
    Graveyard_Stamp_Access = CanReachLocation("Graveyard Stamp")
    stamp3 = AtLeast(3, Cavern_Stamp_Access, Palace_Stamp_Access, Castle_Stamp_Access, Vortex_Stamp_Access, Waterfall_Stamp_Access, Cliff_Stamp_Access, Tent_Stamp_Access, Ocean_Stamp_Access, Tower_Stamp_Access, Graveyard_Stamp_Access)
    circus_a_access = CanReachRegion("Circus A")
    moon_d_access = CanReachRegion("Moon D")
    moon_b_front_access = CanReachRegion("Moon B Front")
    moon_b_back_access = CanReachRegion("Moon B Back")
    fish = Has("Fishing Rod")
    if world.options.high_scores:
        triple6 = Has("Triple Token",count=6)
        world.set_rule(circus_a_to_heart_4,stamp3 & triple6)
    else:
        world.set_rule(circus_a_to_heart_4,stamp3)
    world.set_rule(moon_c_front_to_heart_4,stamp3 & circus_a_access & moon_d_access & moon_b_front_access & moon_b_back_access & fish)
    #heart 5
    heart4 = Has("Heart Piece", count=4)
    sun10 = Has("Sun Piece", count=10)
    suna_access = CanReachRegion("Sun A North")
    moon_a_access = CanReachRegion("Moon A")
    star_aab_access = CanReachRegion("Star AAB")
    world.set_rule(sun_b_to_heart_5, heart4 & sun10 & suna_access & moon_a_access)
    if world.options.high_scores:
        triple7 = Has("Triple Token",count=7)
        world.set_rule(star_castle_a_stage_to_heart_5, heart4 & star_aab_access & triple7)
    else:
        world.set_rule(star_castle_a_stage_to_heart_5, heart4 & star_aab_access)

def set_all_location_rules(world: BombermanLand2World) -> None:
    if world.options.high_scores:
        triple5 = Has("Triple Token", count=5)
        triple6 = Has("Triple Token", count=6)
        triple7 = Has("Triple Token", count=7)
        bought_worn_broom = world.get_location("Worn Broom Bought")
        bought_minecart_ticket = world.get_location("Minecart Ticket Bought")
        bought_boat_ticket = world.get_location("Boat Ticket Bought")
        world.set_rule(bought_worn_broom, triple5)
        world.set_rule(bought_minecart_ticket, triple5)
        world.set_rule(bought_boat_ticket, triple5)


    Jumping_Rope_Access = CanReachLocation("Jumping Rope") #Star
    Unravel_Revel_Access = CanReachLocation("Unravel Revel") #Earth
    Acrobat_Wheel_Access = CanReachLocation("Acrobat Wheel") #Star
    Unicycle_Tilt_Access = CanReachLocation("Unicycle Tilt") #Moon
    Carpet_Ride_Access = CanReachLocation("Carpet Ride") #Star
    Shoot_Em_Up_Access = CanReachLocation("Shoot 'Em Up") #Star
    Whered_It_Go_Access = CanReachLocation("Where'd It Go?") #Star
    Skipping_Stones_Access = CanReachLocation("Skipping Stones") #Star
    Bending_Spoons_Access = CanReachLocation("Bending Spoons") #Star
    Puppet_Master_Access = CanReachLocation("Puppet Master") #Star
    Draw_the_Line_Access = CanReachLocation("Draw the Line") #Star
    Soccer_Striker_Access = CanReachLocation("Soccer Striker") #Moon
    Slingshot_Fling_Access = CanReachLocation("Slingshot Fling") #Moon
    Riding_the_Rails_Access = CanReachLocation("Riding the Rails") #Moon
    Rafter_Swing_Access = CanReachLocation("Rafter Swing") #Moon
    Beyond_Compare_Access = CanReachLocation("Beyond Compare") #Moon
    Pogo_Jumper_Access = CanReachLocation("Pogo Jumper") #Sun
    Count_Em_Up_Access = CanReachLocation("Count 'Em Up") #Sun
    Out_of_Sort_Access = CanReachLocation("Out of Sorts") #Sun
    Blown_Fuse_Access = CanReachLocation("Blown Fuse") #Earth
    Grid_Riddle_Access = CanReachLocation("Grid Riddle") #Sun
    Youre_the_One_Access = CanReachLocation("You're the One") #Earth
    Dicey_Ice_Access = CanReachLocation("Dicey Ice") #Moon
    Up_the_Creek_Access = CanReachLocation("Up the Creek") #Moon
    Make_it_Count_Access = CanReachLocation("Make it Count") #Earth
    Humpty_Bomber_Access = CanReachLocation("Humpty Bomber") #Sun
    Got_the_Moves_Access = CanReachLocation("Got the Moves") #Sun
    Think_Tank_Access = CanReachLocation("Think Tank") #Earth
    Smooth_Sailing_Access = CanReachLocation("Smooth Sailing") #Sun
    Seesaw_Slider_Access = CanReachLocation("Seesaw Slider") #Earth
    Bomb_Factory_Access = CanReachLocation("Bomb Factory") #Sun
    Boom_Tunes_Access = CanReachLocation("Boom Tunes") #Earth
    Balance_or_Boom_Access = CanReachLocation("Balance or Boom") #Sun
    Leaps_and_Bombs_Access = CanReachLocation("Leaps and Bombs") #Sun
    Swim_or_Sink_Access = CanReachLocation("Swim or Sink") #Sun
    Dont_Fall_Access = CanReachLocation("Don't Fall") #Moon
    Rainin_Bombs_Access = CanReachLocation("Rainin' Bombs") #Moon
    Bomb_Throw_Access = CanReachLocation("Bomb Throw") #Moon
    Bowling_for_Bombs_Access = CanReachLocation("Bowling for Bombs") #Star
    Reel_Em_In_Access = CanReachLocation("Reel 'Em In") #Star
    Super_Draw_the_Line_Access = CanReachLocation("Super Draw the Line")
    Super_Soccer_Striker_Access = CanReachLocation("Super Soccer Striker")
    Super_Boom_Tunes_Access = CanReachLocation("Super Boom Tunes")
    Super_Ride_the_Rails_Access = CanReachLocation("Super Ride the Rails")
    Super_Smooth_Sailing_Access = CanReachLocation("Super Smooth Sailing")

    if world.options.high_scores:
        bomb_factory_high = world.get_location("Bomb Factory High Score")
        count_em_up_high = world.get_location("Count 'Em Up High Score")
        balance_or_boom_high = world.get_location("Balance or Boom High Score")
        grid_riddle_high = world.get_location("Grid Riddle High Score")
        humpty_bomber_high = world.get_location("Humpty Bomber High Score")
        out_of_sorts_high = world.get_location("Out of Sorts High Score")
        world.set_rule(bomb_factory_high,Bomb_Factory_Access)
        world.set_rule(balance_or_boom_high,Balance_or_Boom_Access)
        world.set_rule(count_em_up_high,Count_Em_Up_Access)
        world.set_rule(grid_riddle_high,Grid_Riddle_Access)
        world.set_rule(humpty_bomber_high,Humpty_Bomber_Access)
        world.set_rule(out_of_sorts_high,Out_of_Sort_Access)


    All_Star_Minigames = (
            Jumping_Rope_Access &
            Acrobat_Wheel_Access &
            Carpet_Ride_Access &
            Shoot_Em_Up_Access &
            Whered_It_Go_Access &
            Skipping_Stones_Access &
            Bending_Spoons_Access &
            Puppet_Master_Access &
            Draw_the_Line_Access &
            Bowling_for_Bombs_Access &
            Reel_Em_In_Access
    )

    All_Moon_Minigames = (
            Unicycle_Tilt_Access &
            Soccer_Striker_Access &
            Slingshot_Fling_Access &
            Riding_the_Rails_Access &
            Rafter_Swing_Access &
            Beyond_Compare_Access &
            Dicey_Ice_Access &
            Up_the_Creek_Access &
            Dont_Fall_Access &
            Rainin_Bombs_Access &
            Bomb_Throw_Access
    )

    All_Sun_Minigames = (
            Pogo_Jumper_Access &
            Count_Em_Up_Access &
            Out_of_Sort_Access &
            Grid_Riddle_Access &
            Humpty_Bomber_Access &
            Got_the_Moves_Access &
            Smooth_Sailing_Access &
            Bomb_Factory_Access &
            Balance_or_Boom_Access &
            Leaps_and_Bombs_Access &
            Swim_or_Sink_Access
    )

    All_Earth_Minigames = (
            Unravel_Revel_Access &
            Blown_Fuse_Access &
            Youre_the_One_Access &
            Make_it_Count_Access &
            Think_Tank_Access &
            Seesaw_Slider_Access &
            Boom_Tunes_Access
    )

    #requirements for zombie mode (AKA Mummy Rules)
    all_stamps = CanReachLocation("All Stamps Collected and Turn in Found")
    all_earth_pieces = Has("Earth Piece", count=20)
    all_minigames = All_Star_Minigames & All_Moon_Minigames & All_Sun_Minigames & All_Earth_Minigames
    Vs_Trio_Jumping_Rope_Access = CanReachLocation("Vs Trio Jumping Rope")
    Vs_Blue_Acrobat_Wheel_Access = CanReachLocation("Vs Blue Acrobat Wheel")
    Vs_Black_Shoot_Em_Up_Access = CanReachLocation("Vs Black Shoot 'Em Up")
    Vs_Green_Whered_It_Go_Access = CanReachLocation("Vs Green Where'd It Go?")
    Vs_Gold_Bending_Spoons_Access = CanReachLocation("Vs Gold Bending Spoons")
    V2V2_Slingshot_Fling_Access = CanReachLocation("2V2 Slingshot Fling")
    Vs_Goldies_Pogo_Jumper_Access = CanReachLocation("Vs Goldies Pogo Jumper")
    Vs_Black_Youre_The_One_Access = CanReachLocation("Vs Black You're the One")
    Vs_Goldies_Dicey_Ice_Access = CanReachLocation("Vs Goldies Dicey Ice")
    Vs_Green_and_Blue_Up_the_Creek_Access = CanReachLocation("Vs Green and Blue Up the Creek")
    Vs_Aqua_and_Pink_Got_the_Moves_Access = CanReachLocation("Vs Aqua and Pink Got the Moves")
    all_vs_minigames = (
            Vs_Trio_Jumping_Rope_Access &
            Vs_Blue_Acrobat_Wheel_Access &
            Vs_Black_Shoot_Em_Up_Access &
            Vs_Green_Whered_It_Go_Access &
            Vs_Gold_Bending_Spoons_Access &
            V2V2_Slingshot_Fling_Access &
            Vs_Goldies_Pogo_Jumper_Access &
            Vs_Black_Youre_The_One_Access &
            Vs_Goldies_Dicey_Ice_Access &
            Vs_Green_and_Blue_Up_the_Creek_Access &
            Vs_Aqua_and_Pink_Got_the_Moves_Access
    )
    jackfought = CanReachLocation("Bomberhouse Vs Jack")
    queenfought = CanReachLocation("Bomberhouse Vs Queen")
    acefought = CanReachLocation("Bomberhouse Vs Ace")
    mini_access = CanReachLocation("Rescue Mini Bomber")
    boat_access = CanReachLocation("Boat - 50 Star Marks")
    minecart_access = CanReachLocation("Minecart Track Chest 5")
    big_ball = CanReachLocation("Circus B Chest 2")
    puzzle = CanReachLocation("Graveyard Puzzle")
    bball_tall = CanReachLocation("Tall Basketball Hoop")
    all_ninjas = CanReachLocation("All Ninja Bombers Found")
    mummy_done = CanReachLocation("Win Mummy Bomber's Game")
    fivehearts = Has("Heart Piece", count=5)
    heart_1 = CanReachLocation("Aqua Skipping Stones/Pink Puppet Master")
    heart_2 = CanReachLocation("Aqua Unicycle Tilt/Pink Beyond Compare")
    heart_3 = CanReachLocation("Aqua Bomb Factory/Pink Humpty Bomber")
    heart_4 = CanReachLocation("Aqua Circus Show/Pink Praying")
    heart_5 = CanReachLocation("Aqua Thief Bomber/Pink Dance Performance")
    fire_key = Has("Flame Key")
    mummy_rules = (all_stamps & all_earth_pieces & all_minigames & all_vs_minigames & jackfought & queenfought
                   & acefought & mini_access & boat_access & minecart_access & big_ball & puzzle & bball_tall
                   & all_ninjas & mummy_done & fivehearts & heart_1 & heart_2 & heart_3 & heart_4 & heart_5 & fire_key)

    vs_zombie_unravel = world.get_location("Vs Zombie Goldies Unravel Revel")
    vs_zombie_tank = world.get_location("Vs Zombie Black and Girl Think Tank")
    blessing = world.get_location("Star Bomber's Blessing")
    draco_bomber_peace = world.get_location("Draco Bomber at Peace")
    lightning_star = world.get_location("Lightning Piece Star")
    lightning_moon = world.get_location("Lightning Piece Moon")
    lightning_sun = world.get_location("Lightning Piece Sun")
    save_pink_aqua = world.get_location("Save Pink/Save Aqua")
    world.set_rule(vs_zombie_unravel, mummy_rules)
    world.set_rule(vs_zombie_tank, mummy_rules)
    world.set_rule(blessing, mummy_rules)
    world.set_rule(draco_bomber_peace, mummy_rules)
    world.set_rule(lightning_star, mummy_rules)
    world.set_rule(lightning_moon, mummy_rules)
    world.set_rule(lightning_sun, mummy_rules)
    world.set_rule(save_pink_aqua, mummy_rules)




    sun_tower_d_access = CanReachRegion("Sun Tower D")
    cosplay_access = CanReachLocation("Win Cosplay Contest Reward 1")
    earth5 = Has("Earth Piece", count=5)
    sun3 = Has("Sun Piece", count=3)
    earth4 = Has("Earth Piece", count=4)
    sun_tower_minigame_safety = sun_tower_d_access & cosplay_access & earth5 & sun3
    count_em_up = world.get_location("Count 'Em Up")
    out_of_sorts = world.get_location("Out of Sorts")
    bomb_factory = world.get_location("Bomb Factory")
    balance_or_boom = world.get_location("Balance or Boom")
    world.set_rule(count_em_up,cosplay_access & sun_tower_d_access & earth4)
    world.set_rule(out_of_sorts,cosplay_access & sun_tower_d_access & earth4)
    world.set_rule(bomb_factory,cosplay_access & sun_tower_d_access & earth4)
    world.set_rule(balance_or_boom,cosplay_access & sun_tower_d_access & earth4)

    has_aqua_bomb = Has("Aqua Bomb")
    help_aqua = world.get_location("Aqua Helped")
    world.set_rule(help_aqua, has_aqua_bomb)
    aqua_helped = CanReachLocation("Aqua Helped")
    aqua_helped_2 = CanReachRegion("Moon C Front")

    carpet_ride = world.get_location("Carpet Ride")
    moon10 = Has("Moon Piece", count=10)
    world.set_rule(carpet_ride,moon10)

    shoot_em = world.get_location("Shoot 'Em Up")
    skipping_stones = world.get_location("Skipping Stones")
    aqua_moved = Has("Aqua Moved")
    world.set_rule(skipping_stones,aqua_moved)
    world.set_rule(shoot_em,aqua_moved)


    #ALL VS NEED SPECIAL RULES AND NEED ACCESS TO ALL SUN TOWER (can reach sun tower D, Can do cosplay contest, 5 earth pieces, 3 sun pieces) regbomb not needed to clear tower out
    Vs_Trio_Jumping_Rope = world.get_location("Vs Trio Jumping Rope")
    Vs_Zombie_Goldies_Unravel_Revel = world.get_location("Vs Zombie Goldies Unravel Revel")
    Vs_Blue_Acrobat_Wheel = world.get_location("Vs Blue Acrobat Wheel")
    Vs_Black_Shoot_Em_Up = world.get_location("Vs Black Shoot 'Em Up")
    Vs_Green_Whered_It_Go = world.get_location("Vs Green Where'd It Go?")
    Vs_Gold_Bending_Spoons = world.get_location("Vs Gold Bending Spoons")
    TwoVTwo_Slingshot_Fling = world.get_location("2V2 Slingshot Fling")
    Vs_Goldies_Pogo_Jumper = world.get_location("Vs Goldies Pogo Jumper")
    Vs_Black_Youre_the_One = world.get_location("Vs Black You're the One")
    Vs_Goldies_Dicey_Ice = world.get_location("Vs Goldies Dicey Ice")
    Vs_Green_and_Blue_Up_the_Creek = world.get_location("Vs Green and Blue Up the Creek")
    Vs_Aqua_and_Pink_Got_the_Moves = world.get_location("Vs Aqua and Pink Got the Moves")
    Vs_Zombie_Black_and_Girl_Think_Tank = world.get_location("Vs Zombie Black and Girl Think Tank")
    sun2 = Has("Sun Piece", count=2)
    world.set_rule(Vs_Trio_Jumping_Rope,Jumping_Rope_Access & sun2 & aqua_helped & sun_tower_minigame_safety)
    moon2 = Has("Moon Piece", count=2)
    world.set_rule(Vs_Blue_Acrobat_Wheel, Acrobat_Wheel_Access & sun_tower_minigame_safety & aqua_helped & moon2)
    Cavern_Stamp_Access = CanReachLocation("Cavern Stamp")
    Palace_Stamp_Access = CanReachLocation("Palace Stamp")
    Castle_Stamp_Access = CanReachLocation("Castle Stamp")
    Vortex_Stamp_Access = CanReachLocation("Vortex Stamp")
    Waterfall_Stamp_Access = CanReachLocation("Waterfall Stamp")
    Cliff_Stamp_Access = CanReachLocation("Cliff Stamp")
    Tent_Stamp_Access = CanReachLocation("Tent Stamp")
    Ocean_Stamp_Access = CanReachLocation("Ocean Stamp")
    Tower_Stamp_Access = CanReachLocation("Tower Stamp")
    Graveyard_Stamp_Access = CanReachLocation("Graveyard Stamp")
    stamp2 = AtLeast(2, Cavern_Stamp_Access, Palace_Stamp_Access, Castle_Stamp_Access, Vortex_Stamp_Access,
                     Waterfall_Stamp_Access, Cliff_Stamp_Access, Tent_Stamp_Access, Ocean_Stamp_Access,
                     Tower_Stamp_Access, Graveyard_Stamp_Access)
    world.set_rule(Vs_Black_Shoot_Em_Up, Shoot_Em_Up_Access & stamp2)
    moon4 = Has("Moon Piece", count=4)
    world.set_rule(Vs_Green_Whered_It_Go, Whered_It_Go_Access & sun_tower_minigame_safety & aqua_helped & moon4)
    star6 = Has("Star Piece", count=6)
    world.set_rule(Vs_Gold_Bending_Spoons, Bending_Spoons_Access & sun_tower_minigame_safety & aqua_helped_2 & star6)
    moon8 = Has("Moon Piece", count=8)
    world.set_rule(TwoVTwo_Slingshot_Fling, Slingshot_Fling_Access & sun_tower_minigame_safety & moon8 & aqua_helped)
    sun8 = Has("Sun Piece", count=8)
    world.set_rule(Vs_Goldies_Pogo_Jumper, Pogo_Jumper_Access & sun_tower_minigame_safety & aqua_helped & sun8)
    ninjas_found = CanReachLocation("All Ninja Bombers Found")
    world.set_rule(Vs_Black_Youre_the_One, ninjas_found & Youre_the_One_Access)
    star8 = Has("Star Piece", count=8)
    world.set_rule(Vs_Goldies_Dicey_Ice, Dicey_Ice_Access & sun_tower_minigame_safety & aqua_helped & star8)
    star11 = Has("Star Piece", count=11)
    moon11 = Has("Moon Piece", count=11)
    world.set_rule(Vs_Green_and_Blue_Up_the_Creek, Up_the_Creek_Access & sun_tower_minigame_safety & aqua_helped & star11 & moon11)
    heart5 = Has("Heart Piece", count=5)
    world.set_rule(Vs_Aqua_and_Pink_Got_the_Moves, Got_the_Moves_Access & heart5)





    star_castle_a_chest_3 = world.get_location("Star Castle A Chest 3")
    star_castle_a_chest_4 = world.get_location("Star Castle A Chest 4")

    has_pot_bomb = Has("Pot Bomb")
    world.set_rule(star_castle_a_chest_3, has_aqua_bomb)
    world.set_rule(star_castle_a_chest_4,has_pot_bomb)

    basketball_game_reachable = CanReachLocation("Win Basketball Competition")
    heart3 = Has("Heart Piece", count=3)
    tightrope = world.get_location("Tightrope Show")
    world.set_rule(tightrope,heart3 & basketball_game_reachable)
    vsqueen = world.get_location("Bomberhouse Vs Queen")
    big_ball_moved = CanReachLocation("Circus B Chest 2")
    world.set_rule(vsqueen,big_ball_moved & All_Moon_Minigames)

    sun_b_access = CanReachRegion("Sun B")
    circus_b_chest_2 = world.get_location("Circus B Chest 2")
    world.set_rule(circus_b_chest_2,sun_b_access & sun_tower_minigame_safety)

    star_c_access = CanReachRegion("Star C")
    moon12 = Has("Moon Piece", count=12)
    moontriple = Has("Moon Piece Trio")
    has_ruby = Has("Ruby Bomb")
    graveyard_puzzle = world.get_location("Graveyard Puzzle")
    world.set_rule(graveyard_puzzle,has_ruby & has_aqua_bomb & moontriple & moon12 & star_c_access & sun_tower_minigame_safety)

    moon_c_access_back = CanReachRegion("Moon C Back")
    sun_a_north_access = CanReachRegion("Sun A North")
    has_broom = Has("Progressive Broom")
    has_fishing_rod = Has("Fishing Rod")
    ninja = world.get_location("All Ninja Bombers Found")
    world.set_rule(ninja, has_fishing_rod & has_broom & moon_c_access_back & sun_a_north_access & star_c_access)

    mummy_bomber = world.get_location("Win Mummy Bomber's Game")
    sun12 = Has("Sun Piece", count=12)
    suntriple = Has("Sun Piece Trio")
    has_pumpkin = Has("Pumpkin Helm")
    world.set_rule(mummy_bomber, sun12 & suntriple & has_pumpkin)

    moon_e_access = CanReachRegion("Moon E")
    sage_pickup = world.get_location("Pickup the Sage's Borrowed Hat")
    sage_delivery = world.get_location("Deliver the Sage's Borrowed Hat")
    flute = Has("Flute")
    sage_hat = Has("Sage Hat")
    has_bomb = Has("Regular Bomb")
    can_do_soccer = CanReachLocation("Win Soccer Competition")
    world.set_rule(sage_pickup, flute & moon_e_access & (has_bomb | can_do_soccer))
    sage_pickup_done = CanReachLocation("Pickup the Sage's Borrowed Hat")
    world.set_rule(sage_delivery, sage_hat & sage_pickup_done)


    mini_bomber = world.get_location("Rescue Mini Bomber")
    earth15 = Has("Earth Piece", count=15)
    fossil_bomb = Has("Fossil Bomb")
    world.set_rule(mini_bomber,earth15 & fossil_bomb)

    #Draco Bomber at peace?


    if not world.options.require_final_boss:
        bomberhouse_final = world.get_location("Bomberhouse Final Showdown")
        lightning10 = Has("Lightning Piece", count=10)
        world.set_rule(bomberhouse_final, lightning10)
    evil_palace_d_chest = world.get_location("Evil Palace D Chest")
    has_bomb = Has("Regular Bomb")
    world.set_rule(evil_palace_d_chest, has_bomb)

    moon_b_chest = world.get_location("Moon B Chest")
    world.set_rule(moon_b_chest,has_bomb)
    #LIGHTNING PIECE MOON NEEDS RULE
    circus_pray_heart = CanReachLocation("Aqua Circus Show/Pink Praying")
    basketbomb = Has("Basketball Bomb")
    basketball_competition = world.get_location("Win Basketball Competition")
    if world.options.high_scores:
        world.set_rule(basketball_competition, basketbomb & circus_pray_heart & triple7)
    else:
        world.set_rule(basketball_competition, basketbomb & circus_pray_heart)
    moon_e_chest = world.get_location("Moon E Chest")
    has_flute = Has("Flute")
    world.set_rule(moon_e_chest,has_flute & has_pot_bomb)

    heart2 = Has("Heart Piece", count=2)
    soccer_game_done = CanReachLocation("Win Soccer Competition")
    jack_horse = world.get_location("Jack's Horse Returned")
    world.set_rule(jack_horse,soccer_game_done & heart2)

    #lightning piece star needs rule
    soccer_bomb = Has("Soccer Bomb")
    soccer_comp = world.get_location("Win Soccer Competition")
    if world.options.high_scores:
        world.set_rule(soccer_comp,soccer_bomb & triple7)
    else:
        world.set_rule(soccer_comp,soccer_bomb)
    horse_done = CanReachLocation("Jack's Horse Returned")
    vsjack = world.get_location("Bomberhouse Vs Jack")
    world.set_rule(vsjack,horse_done & All_Star_Minigames)

    star_fortune_gate = world.get_location("Fortune Token Star")
    star3 = Has("Star Piece", count=3)
    world.set_rule(star_fortune_gate,star3)


    buried_chest_star_c = world.get_location("Star C Buried Chest")
    buried_bomb = world.get_location("Buried Aqua Bomb")
    world.set_rule(buried_chest_star_c,has_broom)
    world.set_rule(buried_bomb,has_broom)


    has_basketball = Has("Basketball Bomb")
    moon_a_access = CanReachRegion("Moon A")
    tall_hoop = world.get_location("Tall Basketball Hoop")
    world.set_rule(tall_hoop, moon_a_access & has_basketball & sun_tower_minigame_safety)
    buried_chest_sun_b = world.get_location("Sun B Buried Chest")
    world.set_rule(buried_chest_sun_b,has_broom)
    fishing_comp = world.get_location("Win Fishing Competition")
    if world.options.high_scores:
        world.set_rule(fishing_comp, sun_tower_minigame_safety & has_fishing_rod & triple6)
    else:
        world.set_rule(fishing_comp,sun_tower_minigame_safety & has_fishing_rod)
    sumo_comp = world.get_location("Win Sumo Competition")
    stamp6 = AtLeast(6, Cavern_Stamp_Access, Palace_Stamp_Access, Castle_Stamp_Access, Vortex_Stamp_Access, Waterfall_Stamp_Access, Cliff_Stamp_Access, Tent_Stamp_Access, Ocean_Stamp_Access, Tower_Stamp_Access, Graveyard_Stamp_Access)
    fish_done = CanReachLocation("Win Fishing Competition")
    if world.options.high_scores:
        world.set_rule(sumo_comp, stamp6 & fish_done & triple7)
    else:
        world.set_rule(sumo_comp, stamp6 & fish_done)

    #Lightning Piece Sun Trigger
    star_hat = Has("Star Hat")
    star_cape = Has("Star Cape")
    cosplay1 = world.get_location("Win Cosplay Contest Reward 1")
    cosplay2 = world.get_location("Win Cosplay Contest Reward 2")
    world.set_rule(cosplay1, star_hat & star_cape)
    world.set_rule(cosplay2, star_hat & star_cape)

    sumo_done = CanReachLocation("Win Sumo Competition")
    vsAce = world.get_location("Bomberhouse Vs Ace")
    world.set_rule(vsAce,sumo_done & All_Sun_Minigames)

    cavern_stamp_ink = Has("Cavern Stamp Ink")
    palace_stamp_ink = Has("Palace Stamp Ink")
    castle_stamp_ink = Has("Castle Stamp Ink")
    vortex_stamp_ink = Has("Vortex Stamp Ink")
    waterfall_stamp_ink = Has("Waterfall Stamp Ink")
    cliff_stamp_ink = Has("Cliff Stamp Ink")
    tent_stamp_ink = Has("Tent Stamp Ink")
    ocean_stamp_ink = Has("Ocean Stamp Ink")
    tower_stamp_ink = Has("Tower Stamp Ink")
    graveyard_stamp_ink = Has("Graveyard Stamp Ink")

    cavern_stamp = world.get_location("Cavern Stamp")
    world.set_rule(cavern_stamp, cavern_stamp_ink)
    palace_stamp = world.get_location("Palace Stamp")
    world.set_rule(palace_stamp, palace_stamp_ink)
    castle_stamp = world.get_location("Castle Stamp")
    world.set_rule(castle_stamp,star3 & castle_stamp_ink)
    vortex_stamp = world.get_location("Vortex Stamp")
    world.set_rule(vortex_stamp, vortex_stamp_ink)
    waterfall_stamp = world.get_location("Waterfall Stamp")
    world.set_rule(waterfall_stamp,has_flute & has_pot_bomb & waterfall_stamp_ink)
    cliff_stamp = world.get_location("Cliff Stamp")
    world.set_rule(cliff_stamp, cliff_stamp_ink)
    tent_stamp = world.get_location("Tent Stamp")
    world.set_rule(tent_stamp, tent_stamp_ink)
    ocean_stamp = world.get_location("Ocean Stamp")
    world.set_rule(ocean_stamp, ocean_stamp_ink)
    tower_stamp = world.get_location("Tower Stamp")
    world.set_rule(tower_stamp, tower_stamp_ink)
    graveyard_stamp = world.get_location("Graveyard Stamp")
    world.set_rule(graveyard_stamp, graveyard_stamp_ink)

    cavern_stamp_access = CanReachLocation("Cavern Stamp")
    palace_stamp_access = CanReachLocation("Palace Stamp")
    castle_stamp_access = CanReachLocation("Castle Stamp")
    vortex_stamp_access = CanReachLocation("Vortex Stamp")
    waterfall_stamp_access = CanReachLocation("Waterfall Stamp")
    cliff_stamp_access = CanReachLocation("Cliff Stamp")
    tent_stamp_access = CanReachLocation("Tent Stamp")
    ocean_stamp_access = CanReachLocation("Ocean Stamp")
    tower_stamp_access = CanReachLocation("Tower Stamp")
    graveyard_stamp_access = CanReachLocation("Graveyard Stamp")
    all_stamps = world.get_location("All Stamps Collected and Turn in Found")
    world.set_rule(all_stamps, cavern_stamp_access & palace_stamp_access & castle_stamp_access & vortex_stamp_access & waterfall_stamp_access & cliff_stamp_access & tent_stamp_access & ocean_stamp_access & tower_stamp_access & graveyard_stamp_access)

def set_completion_condition(world: BombermanLand2World) -> None:
    world.set_completion_rule(Has("Victory"))