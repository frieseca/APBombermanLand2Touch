from typing import TYPE_CHECKING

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
        for byte in read_results[272:312]:
            if byte & 0x04:
                token_count += 1
       # print("Post minigame count:", token_count)
        tokens_received = sum(1 for n in items_received if n.item == 8)  # counts tokens pieces
        token_count = token_count + tokens_received
        triple_received = sum(1 for n in items_received if n.item == 9) #counts triple tokens
        token_count = token_count + triple_received * 3
       # print("Post received count:",token_count)
        for location in ctx.checked_locations:
          #  print("checked locations", ctx.checked_locations)
            if location == 243 and token_count>0: #NEEDS EDITING FOR ALL SHOPS
                token_count = token_count - 1
      #  print("post shop count",token_count)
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
            (cart<<6)|
            (boat<<7)
        )


        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE8E0, first_item_byte.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE8E1, second_item_byte.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])
        await bizhawk.write(ctx.bizhawk_ctx, [(0x20AE8E2, third_item_byte.to_bytes(1, "little"), BIZHAWK_ARM9_DOMAIN)])

    async def check_minigames(self, ctx: "BizHawkClientContext", read_results) -> None:
        for minigame in range(1,45):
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

    async def check_bomberhouses(self, ctx: "BizHawkClientContext", read_results) -> None:
        if read_results[313] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [245]}]) #bhouse star
        if read_results[314] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [214]}]) #bhouse moon
        if read_results[315] & 0x01: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [269]}]) #bhouse sun
        if read_results[313] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [246]}]) #bhouse star Jack
        if read_results[314] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [215]}]) #bhouse moon Queen
        if read_results[315] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [270]}]) #bhouse sun Ace
        #NEED TO ADD FINAL ONE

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
        if read_results[80] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [255]}])
        if read_results[80] & 0x02: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [256]}])

        if read_results[109] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [260]}]) #Sun Chests
        if read_results[112] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [262]}])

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
        if read_results[170] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [233]}]) #Lightning Piece Moon
        if read_results[184] & 0x40: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [234]}]) #Win Basketball Competition
        if read_results[194] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [239]}]) #Deliver the Sage's Borrowed Hat
        if read_results[182] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [240]}]) #Jack's Horse Returned
        if read_results[76] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [240]}])
        if read_results[182] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [240]}])
        if read_results[182] & 0x10: await ctx.send_msgs([{"cmd": "LocationChecks", "locations": [240]}])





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
        try:
            # Read save data
            save_data = (await bizhawk.read(
                ctx.bizhawk_ctx,
                [(0x20AE7A0, 512, BIZHAWK_ARM9_DOMAIN)]
            ))[0]

            #print(save_data)
            #print(save_data[8])
            #print(save_data[32])
            #print(save_data[8] & 0x40)
            # Check locations

            await self.check_minigames(ctx, save_data)
            await self.check_bomberhouses(ctx, save_data)
            await self.check_chests(ctx, save_data)
            await self.check_events(ctx, save_data)



            await self.distribute_pieces(ctx, ctx.items_received, save_data)
            await self.calc_tokens(ctx, ctx.items_received, save_data)
            await self.give_items(ctx, ctx.items_received, save_data)

            #await bizhawk.write(ctx.bizhawk_ctx, address, values[1].to_bytes(values[2]))

            # Send game clear
            if not ctx.finished_game and (save_data[168] & 0x08):
                await ctx.send_msgs([{
                    "cmd": "StatusUpdate",
                    "status": ClientStatus.CLIENT_GOAL
                }])



        except bizhawk.RequestFailedError:
            # The connector didn't respond. Exit handler and return to main loop to reconnect
            pass