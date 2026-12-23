from os import supports_dir_fd
from typing import TYPE_CHECKING

import worlds.bomberman_land_2.Options
from NetUtils import ClientStatus

import worlds._bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext


BIZHAWK_ARM9_DOMAIN = "ARM9 System Bus"





class BombermanLand2Client(BizHawkClient):
    game = "Bomberman Land Touch! 2"
    system = "NDS"
    patch_suffix = ".apextension"
    items_handling = 0b111
    last_received_item = 0


    async def distribute_pieces(self, ctx: "BizHawkClientContext", items_received, read_results) -> None:
        print("Items: ", items_received)
        if len(items_received) > 0:#
            print(items_received[0].item)
        star_count = sum(1 for n in items_received if (n.item == 1 or n.item == 40 or n.item == 41 ))#counts star pieces
        star_count = star_count + sum(3 for n in items_received if n.item == 42)
        if star_count > 20:
            star_count = 20
        if star_count >16:
            star_count = star_count-16
            star_mask = (1 << star_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7A8, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7A9, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AA, star_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        elif star_count > 8:
            star_count = star_count - 8
            star_mask = (1 << star_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7A8, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7A9, star_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AA, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        else:
            star_mask = (1 << star_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7A8, star_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7A9, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AA, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])


        moon_count = sum(1 for n in items_received if (n.item == 2 or n.item == 40 or n.item == 41))#counts moon pieces
        moon_count = moon_count + sum(3 for n in items_received if n.item == 43)
        if moon_count > 20:
            moon_count = 20
        if moon_count >16:
            moon_count = moon_count-16
            moon_mask = (1 << moon_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AC, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AD, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AE, moon_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        elif moon_count > 8:
            moon_count = moon_count - 8
            moon_mask = (1 << moon_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AC, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AD, moon_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AE, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        else:
            moon_mask = (1 << moon_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AC, moon_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AD, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7AE, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])


        sun_count = sum(1 for n in items_received if (n.item == 3 or n.item == 40))#counts sun pieces
        sun_count = sun_count + sum(3 for n in items_received if n.item == 44)
        if sun_count > 20:
            sun_count = 20
        if sun_count >16:
            sun_count = sun_count-16
            sun_mask = (1 << sun_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B0, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B1, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B2, sun_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        elif sun_count > 8:
            sun_count = sun_count - 8
            sun_mask = (1 << sun_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B0, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B1, sun_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B2, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        else:
            sun_mask = (1 << sun_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B0, sun_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B1, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B2, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])


        earth_count = sum(1 for n in items_received if n.item == 4) #counts earth pieces
        if earth_count > 20:
            earth_count = 20
        if earth_count >16:
            earth_count = earth_count-16
            earth_mask = (1 << earth_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B4, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B5, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B6, earth_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        elif earth_count > 8:
            earth_count = earth_count - 8
            earth_mask = (1 << earth_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B4, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B5, earth_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B6, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        else:
            earth_mask = (1 << earth_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B4, earth_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B5, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B6, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])


        rainbow_count = sum(1 for n in items_received if n.item == 6) #counts rainbow pieces
        if rainbow_count > 5:
            rainbow_count = 5
        if ctx.slot_data["high_scores"]:
            if rainbow_count == 5:
                rainbow_count = rainbow_count - 1
            if read_results[316] & 0x02:
                rainbow_count = rainbow_count +1
        rainbow_mask = (1 << rainbow_count) - 1
        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7BA, rainbow_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        lightning_count = sum(1 for n in items_received if n.item == 7)
        if lightning_count > 10:
            lightning_count = 10
        if lightning_count > 8:
            lightning_count = lightning_count - 8
            lightning_mask = (1 << lightning_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B8, 0xFF.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B9, lightning_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        else:
            lightning_mask = (1 << lightning_count) - 1
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B8, lightning_mask.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7B9, 0x00.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])


    async def calc_tokens(self, ctx: "BizHawkClientContext", items_received, read_results) -> None:
        token_count = 0
        print("we out this bitch")
        if not ctx.slot_data["high_scores"]:
            print("we in this bitch")
            for byte in read_results[268:312]:
                if byte & 0x04:
                    token_count += 1
        #print("Tokens before minus:", token_count)
        tokens_received = sum(1 for n in items_received if n.item == 8)  # counts tokens pieces
        token_count = token_count + tokens_received
        triple_received = sum(1 for n in items_received if n.item == 9) #counts triple tokens
        token_count = token_count + triple_received * 3
        if read_results[323] & 0x08 and token_count > 2: #Dance Tix
            token_count = token_count - 3
        if read_results[323] & 0x10 and token_count > 2: #Cycling Tix
            token_count = token_count - 3
        if read_results[323] & 0x01 and token_count > 1: #Soccer Tix
            token_count = token_count - 2
        if read_results[323] & 0x02 and token_count > 1: #Basketball Tix
            token_count = token_count - 2
        if read_results[323] & 0x04 and token_count > 1: #Fishing Tix
            token_count = token_count - 2
        if read_results[323] & 0x20 and token_count > 2:
            token_count = token_count - 3
        broomdone = 0
        cartdone = 0
        boatdone = 0
        stampsdone = 0
        stampcount = 0
        if token_count >= 1:
            if read_results[339] & 0x01:
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [243]}])
                token_count = token_count - 1
                broomdone = 1
        if token_count >= 2:
            if read_results[339] & 0x02:
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [235]}])
                token_count = token_count - 2
                cartdone = 1
        if token_count >= 2:
            if read_results[339] & 0x04:
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [257]}])
                token_count = token_count - 2
                boatdone = 1
        for location in ctx.checked_locations:
            if location == 243:
                broomdone = 1
            if location == 235:
                cartdone = 1
            if location == 257:
                boatdone = 1
            if location == 287:
                stampsdone = 1
            if location == 277:
                stampcount += 1
            if location == 278:
                stampcount += 1
            if location == 279:
                stampcount += 1
            if location == 280:
                stampcount += 1
            if location == 281:
                stampcount += 1
            if location == 282:
                stampcount += 1
            if location == 283:
                stampcount += 1
            if location == 284:
                stampcount += 1
            if location == 285:
                stampcount += 1
            if location == 286:
                stampcount += 1
        if stampcount == 10:
            if read_results[339] & 0x08:
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [287]}])
                stampsdone = 1

        shop_byte_read = read_results[339] & 0xF0
        shop_seen_byte = (
                shop_byte_read |
                (broomdone << 0) |
                (cartdone << 1) |
                (boatdone << 2) |
                (stampsdone << 3)
        )
        #print("Tokens:", token_count)
        #INPUT STUFF FOR OTHER TICKETS
        await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE8F3, shop_seen_byte.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)], [(0x20AE8F3, read_results[339].to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7C0, token_count.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])


    async def give_items(self, ctx: "BizHawkClientContext", items_received, read_results) -> None:
        basketball = 0
        pot = 0
        fossil = 0
        magnet = 0
        aqua = 0
        ruby = 0
        cart = 0
        boat = 0
        fishing_rod = 0
        inner_tube = 0
        broom = 0
        ninja_star = 0
        bomb = 0
        soccer = 0
        star_hat = 0
        evil_hat = 0
        flute = 0
        pumpkin = 0
        sage = 0
        circus_hat = 0
        star_cape = 0
        evil_cape = 0

        for item in items_received:
            if item.item == 10: basketball = 1
            if item.item == 11: pot = 1
            if item.item == 12: fossil = 1
            if item.item == 13: magnet = 1
            if item.item == 14: aqua = 1
            if item.item == 15: ruby = 1
            if item.item == 16: cart = 1
            if item.item == 17: boat = 1
            if item.item == 18: fishing_rod = 1
            if item.item == 19: inner_tube = 1
            if item.item == 20: broom += 1
            if item.item == 21: ninja_star = 1
            if item.item == 24: bomb = 1
            if item.item == 25: soccer = 1
            if item.item == 26: star_hat = 1
            if item.item == 27: evil_hat = 1
            if item.item == 28: flute = 1
            if item.item == 29: pumpkin = 1
            if item.item == 31: sage = 1
            if item.item == 32: star_cape = 1
            if item.item == 33: evil_cape = 1

        if read_results[320] & 0x10:
            circus_hat = 1

        first_item_byte = (
        (star_hat<<0)|
        (evil_hat<<1)|
        (flute<<2)|
        (pumpkin<<3)|
        (circus_hat<<4)|
        (sage<<5)|
        (star_cape<<6)|
        (evil_cape<<7)
        )
        if broom < 2:
            second_item_byte = (
            (fishing_rod<<0)|
            (inner_tube<<1)|
            (broom<<2)|
            (ninja_star<<3)|
            (bomb<<6)|
            (soccer<<7)
            )
        else:
            second_item_byte = (
            (fishing_rod<<0)|
            (inner_tube<<1)|
            (1<<2)|
            (ninja_star<<3)|
            (1<<4)|
            (bomb<<6)|
            (soccer<<7)
            )
        third_item_byte = (
            (basketball<<0)|
            (pot<<1)|
            (fossil<<2)|
            (magnet<<3)|
            (aqua<<4)|
            (ruby<<5)|
            (1<<6)| #blocks shop
            (1<<7) #blocks shop
        )


        await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE8E0, first_item_byte.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)], [(0x20AE8E0, read_results[320].to_bytes(1,"little"), BIZHAWK_ARM9_DOMAIN)])
        await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE8E1, second_item_byte.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)], [(0x20AE8E1, read_results[321].to_bytes(1,"little"), BIZHAWK_ARM9_DOMAIN)])
        await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE8E2, third_item_byte.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)], [(0x20AE8E2, read_results[322].to_bytes(1,"little"), BIZHAWK_ARM9_DOMAIN)])

    async def check_minigames(self, ctx: "BizHawkClientContext", read_results) -> None:
        for minigame in range(1,46):
            if read_results[267 + minigame] & 0x01:
                await ctx.send_msgs([{
                    "cmd": "LocationChecks",
                    "locations": [minigame]
                }])
            if minigame in [1,2,3,6,7,9,13,17,22,23,24,27,28]:
                if read_results[267 + minigame] & 0x02:
                    await ctx.send_msgs([{
                        "cmd": "LocationChecks",
                        "locations": [minigame + 100]
                    }])
            if ctx.slot_data["high_scores"]:
                if read_results[267 + minigame] & 0x04:
                    await ctx.send_msgs([{
                        "cmd": "LocationChecks",
                        "locations": [minigame + 300]
                    }])

    async def check_bomberhouses(self, ctx: "BizHawkClientContext", read_results) -> None:
        if read_results[313] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [245]}]) #bhouse star
        if read_results[314] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [214]}]) #bhouse moon
        if read_results[315] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [269]}]) #bhouse sun
        if read_results[313] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [246]}]) #bhouse star Jack
        if read_results[314] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [215]}]) #bhouse moon Queen
        if read_results[315] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [270]}]) #bhouse sun Ace
        if not ctx.slot_data["require_final_boss"]:
            if read_results[316] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [230]}]) #bhouse final boss

    async def check_chests(self, ctx: "BizHawkClientContext", read_results) -> None:
        if read_results[82] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [201]}]) #Star Castle Chests 1-4
        if read_results[82] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [202]}])
        if read_results[82] & 0x20: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [203]}])
        if read_results[82] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [204]}])

        if read_results[126] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [205]}]) #Minecart Chest 1-5
        if read_results[126] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [206]}])
        if read_results[126] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [207]}])
        if read_results[126] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [208]}])
        if read_results[126] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [209]}])

        if read_results[104] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [216]}]) #Circus B Chest 1-2
        if read_results[104] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [217]}])

        if read_results[146] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [223]}]) #Earth C and D Chests
        if read_results[146] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [224]}])
        if read_results[148] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [225]}])
        if read_results[148] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [226]}])

        if read_results[150] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [229]}]) #Evil Palace Chests
        if read_results[156] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [231]}])

        if read_results[94] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [232]}]) #Moon Chests
        if read_results[96] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [236]}])
        if read_results[100] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [238]}])

        if read_results[78] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [248]}]) #Star Chests
        if read_results[80] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [255]}])
        if read_results[80] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [256]}])

        if read_results[109] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [260]}]) #Sun Chests
        if read_results[112] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [262]}])

        if read_results[88] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [250]}]) #Star Castle D Capsules
        if read_results[88] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [251]}])
        if read_results[88] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [252]}])
        if read_results[88] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [253]}])
        if read_results[88] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [254]}])

    async def check_events(self, ctx: "BizHawkClientContext", read_results) -> None:
        if read_results[179] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [200]}]) #Star Bomber's Blessing
        if read_results[185] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [213]}]) #Tightrope
        if read_results[140] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [218]}]) #Graveyard Puzzle
        if read_results[193] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [219]}]) #Ninjas
        if read_results[196] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [220]}]) #Mummy
        if read_results[194] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [221]}]) #Pickup Sage's Hat
        if read_results[188] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [222]}]) #Rescued Mini Bomber
        if read_results[148] & 0x20: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [227]}]) #Draco Bomber at Peace
        if read_results[106] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [228]}]) #Find Evil Key
        if read_results[90] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [228]}]) #Find Evil Key
        if read_results[170] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [233]}]) #Lightning Piece Moon Pink
        if read_results[167] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [233]}]) #Lightning Piece Moon Aqua
        if read_results[92] & 0x80: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [234]}]) #Win Basketball Competition
        if read_results[194] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [239]}]) #Deliver the Sage's Borrowed Hat
        if read_results[182] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [240]}]) #Jack's Horse Returned
        if read_results[76] & 0x20: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [241]}]) #Star B Shake Tree
        if read_results[162] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [242]}]) #Lightning Piece Star
        if read_results[182] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [244]}]) #Win Soccer Comp
        if read_results[78] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [249]}]) #Buried Aqua Bomb
        if read_results[111] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [258]}]) #Sun A Shakeable Tree 1
        if read_results[111] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [259]}]) #Sun A Shaeable Tree 2
        if read_results[112] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [261]}]) #Tall Basketball
        if read_results[186] & 0x80: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [263]}]) #Fishing
        if read_results[187] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [265]}]) #Sumo
        if read_results[172] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [266]}]) #Lightning Piece Sun
        if read_results[186] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [267]}]) #Cosplay 1
        if read_results[186] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [268]}]) #Cosplay 2
        if read_results[198] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [247]}]) #Fortune Star
        if read_results[198] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [237]}]) #Fortune Moon
        if read_results[198] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [264]}]) #Fortune Sun
        if read_results[238] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [276]}]) #Save Aqua
        if read_results[167] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [276]}]) #Save Pink


    async def check_boat(self, ctx: "BizHawkClientContext", read_results) -> None:
        boat1 = read_results[116].bit_count()
        boat2 = read_results[117].bit_count()
        boat3 = read_results[118].bit_count()
        boat4 = read_results[119].bit_count()
        boat5 = read_results[120].bit_count()
        boat6 = read_results[121].bit_count()
        boat7 = read_results[122].bit_count()
        allboat = boat1 + boat2 + boat3 + boat4 + boat5 + boat6 + boat7
        #print("All Boat", allboat)
        if allboat >= 20:
            await ctx.send_msgs([{
                "cmd": "LocationChecks",
                "locations": [210]
            }])
        if allboat >= 35:
            await ctx.send_msgs([{
                "cmd": "LocationChecks",
                "locations": [211]
            }])
        if allboat >= 50:
            await ctx.send_msgs([{
                "cmd": "LocationChecks",
                "locations": [212]
            }])

    async def stamp_handler(self, ctx: "BizHawkClientContext", items_received, read_results) -> None:
        if len(items_received) > 0:
            # Check the stamp items received. If not received set to 0. If received do not edit and check for check to be cleared
            cavern_ink = 0
            palace_ink = 0
            castle_ink = 0
            vortex_ink = 0
            waterfall_ink = 0
            cliff_ink = 0
            tent_ink = 0
            ocean_ink = 0
            tower_ink = 0
            graveyard_ink = 0
            cavern_read = 0
            palace_read = 0
            castle_read = 0
            vortex_read = 0
            waterfall_read = 0
            cliff_read = 0
            tent_read = 0
            ocean_read = 0
            tower_read = 0
            graveyard_read = 0
            for item in items_received:
                if item.item == 80:
                    cavern_ink = 1
                if item.item == 81:
                    palace_ink = 1
                if item.item == 82:
                    castle_ink = 1
                if item.item == 83:
                    vortex_ink = 1
                if item.item == 84:
                    waterfall_ink = 1
                if item.item == 85:
                    cliff_ink = 1
                if item.item == 86:
                    tent_ink = 1
                if item.item == 87:
                    ocean_ink = 1
                if item.item == 88:
                    tower_ink = 1
                if item.item == 89:
                    graveyard_ink = 1
            if cavern_ink :
                if read_results[73] & 0x01:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [277]}])
                    cavern_read = 1

            if palace_ink:
                if read_results[73] & 0x02:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [278]}])
                    palace_read = 1
            if castle_ink:
                if read_results[72] & 0x01:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [279]}])
                    castle_read = 1
            if vortex_ink:
                if read_results[72] & 0x02:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [280]}])
                    vortex_read = 1
            if waterfall_ink:
                if read_results[72] & 0x04:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [281]}])
                    waterfall_read = 1
            if cliff_ink:
                if read_results[72] & 0x08:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [282]}])
                    cliff_read = 1
            if tent_ink:
                if read_results[72] & 0x10:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [283]}])
                    tent_read = 1
            if ocean_ink:
                if read_results[72] & 0x20:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [284]}])
                    ocean_read = 1
            if tower_ink:
                if read_results[72] & 0x40:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [285]}])
                    tower_read = 1
            if graveyard_ink:
                if read_results[72] & 0x80:
                    await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [286]}])
                    graveyard_read = 1
            stamp_byte_2 = (
                    (cavern_read << 0) |
                    (palace_read << 1)
            )
            stamp_byte_1 = (
                (castle_read << 0) |
                (vortex_read << 1) |
                (waterfall_read << 2) |
                (cliff_read << 3) |
                (tent_read << 4) |
                (ocean_read << 5) |
                (tower_read << 6) |
                (graveyard_read << 7)
            )
            print("read 72", read_results[72])
            print("read 73", read_results[73])
            await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE7E8, stamp_byte_1.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)],
                                        [(0x20AE7E8, read_results[72].to_bytes(1,"little"), BIZHAWK_ARM9_DOMAIN)])
            await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE7E9, stamp_byte_2.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)],
                                        [(0x20AE7E9, read_results[73].to_bytes(1,"little"), BIZHAWK_ARM9_DOMAIN)])


    async def heart_handler(self, ctx: "BizHawkClientContext", items_received, read_results) -> None:
        heart_count = sum(1 for n in items_received if (n.item == 5))#counts heart pieces
        if heart_count > 5:
            heart_count = 5
        heart_byte1 = 0
        heart_byte2 = 0
        pink=0
        aqua=0
        if read_results[275] & 0x02: #Aqua Skipping Stones
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [271]}])
                if heart_count>= 1:
                    heart_byte1 = heart_byte1 | 0x01
                    aqua += 1
        elif read_results[277] & 0x02: #Pink Puppet Master
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [271]}])
                if heart_count>= 1:
                    heart_byte1 = heart_byte1 | 0x20
                    pink += 1
        else: #All default to aqua because she is better - Fight me
                if heart_count >= 1:
                    heart_byte1 = heart_byte1 | 0x01
                    aqua += 1

        if read_results[271] & 0x02: #Aqua Unicycle Tilt
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [272]}])
                if heart_count >= 2:
                    heart_byte1 = heart_byte1 | 0x02
                    aqua += 1
        elif read_results[283] & 0x02: #Pink Beyond Compare
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [272]}])
                if heart_count >= 2:
                    heart_byte1 = heart_byte1 | 0x40
                    pink += 1
        else:
                if heart_count >= 2:
                    heart_byte1 = heart_byte1 | 0x02
                    aqua += 1
        if read_results[298] & 0x02: #Aqua Bomb Factory
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [273]}])
                if heart_count >= 3:
                    heart_byte1 = heart_byte1 | 0x04
                    aqua += 1
        elif read_results[293] & 0x02: #Pink Humpty Bomber
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [273]}])
                if heart_count >= 3:
                    heart_byte1 = heart_byte1 | 0x80
                    pink += 1
        else:
                if heart_count >= 3:
                    heart_byte1 = heart_byte1 | 0x04
                    aqua += 1

        if read_results[168] & 0x80: #Aqua Circus Show
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [274]}])
                if heart_count >= 4:
                    heart_byte1 = heart_byte1 | 0x08
                    aqua += 1
        elif read_results[164] & 0x80: #Pink Praying
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [274]}])
                if heart_count >= 4:
                    heart_byte2 = heart_byte2 | 0x01
                    pink += 1
        else:
                if heart_count >= 4:
                    heart_byte1 = heart_byte1 | 0x08
                    aqua += 1

        if read_results[169] & 0x20: #Aqua Thief Bomber
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [275]}])
                if heart_count >= 5:
                    heart_byte1 = heart_byte1 | 0x10
                    aqua += 1
        elif read_results[165] & 0x20: #Pink Dance Show
                await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [275]}])
                if heart_count >= 5:
                    heart_byte2 = heart_byte2 | 0x02
                    pink += 1
        else:
                if heart_count >= 5:
                    heart_byte1 = heart_byte1 | 0x10
                    aqua += 1
        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7BC, heart_byte1.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7BD, heart_byte2.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        #The following portion handles soft locks that can occur in the zombie mode.
        #They are related to girl choice so I put them here. Crossing my fingers
        #that counting these will work properly for predicting the girl.
        if read_results[248] & 0x40:
            starbomb_antisoftlock_byte = read_results[179] | 0x02
            await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE853, starbomb_antisoftlock_byte.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)],[(0x20AE853, read_results[179].to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)] )
            if aqua>=pink:
                aqua_write = read_results[170] | 0x04
                await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE84A, aqua_write.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            else:
                pink_write = read_results[166]|0x10
                await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE846, pink_write.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            if read_results[269] & 0x02: #if unravel revel zombies already played
                unravel_done = read_results[249] & 0xFD
                await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE899, unravel_done.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)], [(0x20AE899, read_results[249].to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
            if read_results[106] & 0x01:
                close_chest = read_results[106] & 0xFE
                await bizhawk.guarded_write(ctx.bizhawk_ctx, [(0x20AE80A, close_chest.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)], [(0x20AE80A, read_results[106].to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])



    async def give_keys(self, ctx: "BizHawkClientContext", items_received, read_results) -> None:
        keywrite = 0
        for n in items_received:
            if(n.item == 60): #forest key
                keywrite = keywrite | 0x01
            if(n.item == 61): #flame key
                keywrite = keywrite | 0x02
            if(n.item == 62): # spring and light key
                keywrite = keywrite | 0x0C
            if(n.item == 63): #evil key
                keywrite = keywrite | 0x10
        print("Keys:", keywrite)
        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE7BE, keywrite.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])

    async def transport_access(self, ctx: "BizHawkClientContext", items_received, read_results) -> None:
        minecart = 0
        boat = 0
        cannon = 0
        blessing = 0
        writecanboat = read_results[206]
        for n in items_received:
            if n.item == 16:
                minecart = 1
            if n.item == 17:
                boat = 1
            if n.item == 50:
                blessing = 1
            if n.item == 71:
                cannon = 1
        if minecart == 1:
            writecart = read_results[204] | 0x01
            await bizhawk.write(ctx.bizhawk_ctx,[(0x20AE86C, writecart.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        if boat == 1:
            writecanboat = writecanboat | 0x02
        if cannon == 1:
            writecanboat = writecanboat | 0x04
        else:
            writecanboat = writecanboat & 0xFB
        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE86E, writecanboat.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        if blessing == 1:
            writeblessing = read_results[179] | 0x20
            await bizhawk.guarded_write(ctx.bizhawk_ctx,[(0x20AE853, writeblessing.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)], [(0x20AE853, read_results[179].to_bytes(1,"little"), BIZHAWK_ARM9_DOMAIN)])
        else:
            writeblessing = read_results[179] & 0xDF
            await bizhawk.guarded_write(ctx.bizhawk_ctx,[(0x20AE853, writeblessing.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)], [(0x20AE853, read_results[179].to_bytes(1,"little"), BIZHAWK_ARM9_DOMAIN)])

    async def check_discoveries(self, ctx: "BizHawkClientContext", items_received, read_results) -> None:
        if read_results[212] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [400]}]) #Star Castle B
        if read_results[212] & 0x20: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [401]}])
        if read_results[212] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [402]}]) #Star Castle D
        if read_results[212] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [403]}]) #Star A
        if read_results[212] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [404]}])
        if read_results[212] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [405]}])
        if read_results[212] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [406]}]) #Star D
        if read_results[213] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [407]}]) #Moon A
        if read_results[213] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [408]}])
        if read_results[213] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [409]}])
        if read_results[213] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [410]}])
        if read_results[213] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [411]}]) #Moon E
        if read_results[213] & 0x20: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [412]}]) #Moon Circus A
        if read_results[213] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [413]}])
        if read_results[213] & 0x80: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [414]}]) #Moon Circus C
        if read_results[214] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [415]}]) #Sun A
        if read_results[214] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [416]}])
        if read_results[214] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [417]}])
        if read_results[214] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [418]}]) #Sun D
        if read_results[214] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [419]}]) #Sun Tower A
        if read_results[214] & 0x20: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [420]}])
        if read_results[214] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [421]}])
        if read_results[214] & 0x80: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [422]}]) #Sun Tower D
        if read_results[215] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [423]}]) #Earth A
        if read_results[215] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [424]}])
        if read_results[215] & 0x04: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [425]}])
        if read_results[215] & 0x08: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [426]}]) #Earth D
        if read_results[215] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [400]}]) #Evil Palace A
        if read_results[215] & 0x20: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [400]}])
        if read_results[215] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [400]}])
        if read_results[215] & 0x80: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [400]}]) #Evil Palace D


    async def validate_rom(self, ctx: "BizHawkClientContext") -> bool:
        try:
            # Check ROM name/patch version
            #rom_name = bytes([byte for byte in rom_name_bytes if byte != 0]).decode("ascii")
            rom_name = ((await bizhawk.read(ctx.bizhawk_ctx, [(0, 12, "ROM")]))[0]).decode("ascii")
            print("ROM NAME:",rom_name)
            if rom_name != "TCHBMBMNLND2":
                return False  # Not a MYGAME ROM
        except bizhawk.RequestFailedError:
            return False  # Not able to get a response, say no for now

        # This is a MYGAME ROM
        ctx.game = self.game
        ctx.items_handling = 0b111
        ctx.want_slot_data = True
        print("We got through the validate rom check")
        return True

    async def game_watcher(self, ctx: "BizHawkClientContext") -> None:
        if ctx.slot_data == None:
            return
        try:
            # Read save data
            save_data = (await bizhawk.read(
                ctx.bizhawk_ctx,
                [(0x20AE7A0, 512, BIZHAWK_ARM9_DOMAIN)]
            ))[0]

            await self.check_minigames(ctx, save_data)
            await self.check_bomberhouses(ctx, save_data)
            await self.check_chests(ctx, save_data)
            await self.check_events(ctx, save_data)
            await self.check_boat(ctx, save_data)
            await self.transport_access(ctx, ctx.items_received, save_data)

            if ctx.slot_data["location_checks"]:
                await self.check_discoveries(ctx, ctx.items_received, save_data)

            await self.heart_handler(ctx, ctx.items_received, save_data)
            await self.distribute_pieces(ctx, ctx.items_received, save_data)
            await self.calc_tokens(ctx, ctx.items_received, save_data)
            await self.give_items(ctx, ctx.items_received, save_data)
            await self.stamp_handler(ctx, ctx.items_received, save_data)
            await self.give_keys(ctx, ctx.items_received, save_data)

            # Send game clear
            if not ctx.finished_game and (save_data[150] & 0x10):
                await ctx.send_msgs([{
                    "cmd": "StatusUpdate",
                    "status": ClientStatus.CLIENT_GOAL
                }])



        except bizhawk.RequestFailedError:
            # The connector didn't respond. Exit handler and return to main loop to reconnect
            pass