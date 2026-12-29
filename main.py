import discord 
from discord.ext import commands
#import socket
import asyncio
 

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')
    print('initialization was successfully')
    print('------')
    print(f"commands: {len(bot.tree.get_commands())}")

#@bot.command()
#async def msg(ctx):
    

#syncs the commands with Discord
@bot.command()
@commands.has_permissions(administrator=True)
async def sync(ctx):
    await bot.tree.sync()
    await ctx.send("Commands synced successfully.")


@bot.command()
@commands.has_permissions(administrator=True)
async def shutdown(ctx):
    await ctx.send("Shutting down the bot...")
    await asyncio.sleep(2)  # Optional
    await ctx.send("bot has gone offline")
    await bot.close()
    

class ODView(discord.ui.View):
    @discord.ui.button(
        label="Order Now!",
        style=discord.ButtonStyle.green
    )
    async def order_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
        ):
        view = discord.ui.View()
        view.add_item(cataSelect())    
        await interaction.response.send_message(view=view,
            ephemeral=True,
        )


#amount list view
class amView(discord.ui.View):
    def __init__(self, spl):
        super().__init__()
        self.add_item(amSelect(spl))
#DO NOT REMOVE THE "spl" VARIABLE



class loggView(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.add_item(logsSelect())

class oreView(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.add_item(oresSelect())

class baView(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.add_item(barsSelect())

class rcView(discord.ui.View):
    def __init__(self ):
        super().__init__()
        self.add_item(relicsSelect())

class fsView(discord.ui.View):
    def __init__(self ):
        super().__init__()
        self.add_item(fishingSelect())


class cookView(discord.ui.View):
    def __init__(self ):
        super().__init__()
        self.add_item(cookingSelect())


class spView(discord.ui.View):
    def __init__(self ):
        super().__init__()
        self.add_item(spellSelect())



class miscView(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.add_item(miscSelect())


class pt1View(discord.ui.View):
    def __init__(self ):
        super().__init__()
        self.add_item(poT1Select())

class pt2View(discord.ui.View):
    def __init__(self ):
        super().__init__()
        self.add_item(poT2Select())

class pt3View(discord.ui.View):
    def __init__(self ):
        super().__init__()
        self.add_item(poT3Select())



class cataSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="logs",
                description="all the logs you need"
            ),
            discord.SelectOption(
                label="ores",
                description="all the ores you need"
            ),
            discord.SelectOption(
                label="bars",
                description="all the bars you need"
            ),
            discord.SelectOption(
                label="relics",
                description="all the relics you need"
            ),
            discord.SelectOption(
                label="fishing",
                description="all the fishes you need"
            ),
            discord.SelectOption(
                label="cooking",
                description="all the food you need"
            ),
            discord.SelectOption(
                label="potions Tier 1",
                description="all the potions you need"
            ),
            discord.SelectOption(
                label="potions Tier 2",
                description="all the potions you need"
            ),
            discord.SelectOption(
                label="potions Tier 3",
                description="all the potions you need"
            ),
            discord.SelectOption(
                label="spellbinding",
                description="all the spellbinding materials you need"
            ),
            discord.SelectOption(
                label="miscellaneous",
                description="all the miscellaneous items you need (do not)"
            ),  

        ]
        super().__init__(
            placeholder="select a category",
            options=options
        )


    async def callback(self, interaction: discord.Interaction):
            
            sel = self.values[0]
  
            if sel == "logs":
                await interaction.response.edit_message(content="Logs list", view=loggView() ,)
            elif sel == "ores":
                await interaction.response.edit_message(content="Ores list", view=oreView())
            elif sel == "bars":
                await interaction.response.edit_message(content="Bars list",view=baView())
            elif sel == "relics":
                await interaction.response.edit_message(content="Relics list",view=rcView())
            elif sel == "fishing":
                await interaction.response.edit_message(content="Fishing list", view=fsView())
            elif sel == "cooking":
                await interaction.response.edit_message(content="Cooking list", view=cookView())
            elif sel == "potions Tier 1":
                await interaction.response.edit_message(content="potions list", view=pt1View())
            elif sel == "potions Tier 2":
                await interaction.response.edit_message(content="potions list", view=pt2View())
            elif sel == "potions Tier 3":
                await interaction.response.edit_message(content="potions list", view=pt3View())
            elif sel == "spellbinding":
                await interaction.response.edit_message(content="Spellbinding list", view=spView())
            elif sel == "miscellaneous":
                await interaction.response.edit_message(content="unfinished.\nplease go back", ephemeral=True)



class logsSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Pine Logs",
                description="just a regular pine log"
            ),
            discord.SelectOption(
                label="birch Logs",
                description="just a regular birch log"
            ),
            discord.SelectOption(
                label="Dead Logs",
                description="just a regular dead log"
            ),
            discord.SelectOption(
                label="apple Logs",
                description="just a regular apple log"
            ),
            discord.SelectOption(
                label="chesnut Logs",
                description="just a regular chesnut log"
            ),
            discord.SelectOption(
                label="oak Logs",
                description="just a regular oak log"
            ),
            discord.SelectOption(
                label="maple Logs",
                description="just a regular maple log"
            ),
            discord.SelectOption(
                label="olive Logs",
                description="just a regular olive log"
            ),
            discord.SelectOption(
                label="stinkwood Logs",
                description="just a regular stinkwood log"
            ),  
            discord.SelectOption(
                label="willow Logs",
                description="just a regular willow log"
            ),
            discord.SelectOption(
                label="palm Logs",
                description="just a regular palm log"
            ),
            discord.SelectOption(
                label="magic Logs",
                description="just a regular magic log"
            ),
            discord.SelectOption(
                label="pear Logs",
                description="just a regular pear log"
            ),
            discord.SelectOption(
                label="lime Logs",
                description="just a regular lime log"
            ),
            discord.SelectOption(
                label="ironbark Logs",
                description="just a regular ironbark log"
            ),
        ]

        super().__init__(
            placeholder="select a log type",
            options=options
        )
    async def callback(self, interaction: discord.Interaction): 
        spl = self.values[0]

        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)


class amSelect(discord.ui.Select):
    def __init__(self, spl):

        self.spl = spl
        options = [
            discord.SelectOption(
                label="500",
                
            ),
            discord.SelectOption(
                label="1000",
                
            ),
            discord.SelectOption(
                label="2000",
                
            ),
            discord.SelectOption(
                label="3000",
             
            ),
            discord.SelectOption(
                label="4000",
                
            ),
            discord.SelectOption(
                label="5000",
               
            ),
            discord.SelectOption(
                label="10000",
                
            ),
            discord.SelectOption(
                label="20000",
                
            ),
            discord.SelectOption(
                label="50000",
                
            ),  
            discord.SelectOption(
                label="100000",
                
            )
            
        ]

        super().__init__(
            placeholder="select an amount", 
            options=options
        )

    async def callback(self, interaction: discord.Interaction):
        amo = self.values[0]
        coresp = await interaction.guild.create_text_channel(name=f"{self.spl}-{amo}" )
        embed = discord.Embed(title=f"{self.spl}-{amo}" , description="placeholder \nhey" ,
                color=discord.Colour.blue())
        
        await asyncio.sleep(1) 
        
        await coresp.send("<@&1398408933642600529>",embed=embed)   
        await interaction.response.send_message(content="order went through successfully\n\nif anything goes wrong contact the bot developer or the managment team", ephemeral=True)
        print(coresp)


  


class oresSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Copper Ore",
                description="just a regular copper ore"
            ),
            discord.SelectOption(
                label="tin Ore",
                description="just a regular tin ore"
            ),
            discord.SelectOption(
                label="iron Ore",
                description="just a regular iron ore"
            ),
            discord.SelectOption(
                label="coal",
                description="just a regular coal"
            ),
            discord.SelectOption(
                label="salt",
                description="just a regular salt"
            ),
            discord.SelectOption(
                label="crimsleel Ore",
                description="just a regular crimsleel ore"
            ),
            discord.SelectOption(
                label="gold Ore",
                description="just a regular gold ore"
            ),
            discord.SelectOption(
                label="mythan ore",
                description="just a regular mythan ore"
                 ),
            discord.SelectOption(
                label="pink salt",
                description="just a regular pink salt"
            ),
            discord.SelectOption(
                label="sandstone",
                description="just a regular sandstone"
            ),
            discord.SelectOption(
                label="cobalt Ore",
                description="just a regular cobalt ore"
            ),  
            discord.SelectOption(
                label="varaxium",
                description="just a regular varaxium"
            ),
            discord.SelectOption(
                label="black salt",
                description="just a regular black salt"
            ),
            discord.SelectOption(
                label="magic Ore",
                description="just a regular magic ore"
            ),
            discord.SelectOption(
                label="obsidian Ore",
                description="just a regular obsidian ore"
            ),
            
        ]

        super().__init__(
            placeholder="select an ore type",
            options=options
        )
    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 

        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)



class barsSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="bronze Bars",
                description="just a regular bronze bar"
            ),
            discord.SelectOption(
                label="silver Bars",
                description="just a regular silver bar"
            ),
            discord.SelectOption(
                label="iron Bars",
                description="just a regular iron bar"
            ),
            discord.SelectOption(
                label="crimsleel Bars",
                description="just a regular crimsleel bar"
            ),
            discord.SelectOption(
                label="gold Bars",
                description="just a regular gold bar"
            ),
            discord.SelectOption(
                label="mythan Bars",
                description="just a regular mythan bar"
            ),
            discord.SelectOption(
                label="cobalt Bars",
                description="just a regular cobalt bar"
            ),  
            discord.SelectOption(
                label="varaxite Bars",
                description="just a regular varaxite bar"
            ),
            
            discord.SelectOption(
                label="magic Bars",
                description="just a regular magic bar"
            ),
            discord.SelectOption(
                label="obsidian Bars",
                description="just a regular obsidian bar"
            ), 
            
            
        ]

        super().__init__(
            placeholder="select an ingot type",
            options=options
        )

    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)


class relicsSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Relic of Accuracy",
                description="just a regular relic of accuracy"
            ),
            discord.SelectOption(
                label="Relic of Guarding",
                description="just a regular relic of guarding"
            ),
            discord.SelectOption(
                label="Relic of healing",
                description="just a regular relic of healing"
            ),
            discord.SelectOption(
                label="Relic of Wealth",
                description="just a regular relic of wealth"
            ),
            discord.SelectOption(
                label="Relic of power",
                description="just a regular relic of power"
            ),
            discord.SelectOption(
                label="Relic of Nature",
                description="just a regular relic of nature"
            ),
            discord.SelectOption(
                label="Relic of Fire",
                description="just a regular relic of fire"
            ),
            discord.SelectOption(
                label="Relic of Damage",
                description="just a regular relic of damage"
            ),
            discord.SelectOption(
                label="Relic of Leeching",
                description="just a regular relic of leeching"
            ),  
            discord.SelectOption(
                label="Relic of Experience",
                description="just a regular relic of experience"
            ),
            discord.SelectOption(
                label="Relic of Wisdom",
                description="just a regular relic of wisdom"
            ),
            discord.SelectOption(
                label="Ice Relic",
                description="just a regular ice relic"
            ),
            discord.SelectOption(
                label="Cursed Relic",
                description="just a regular cursed relic"
            ),
            discord.SelectOption(
                label="Relic of Efficiency",
                description="just a regular relic of efficiency"
            ),
            discord.SelectOption(
                label="Relic of the Unbroken",
                description="just a regular relic of the unbroken"
            ),
            discord.SelectOption(
                label="Relic of Affliction",
                description="just a regular relic of affliction"
            ),
        ]

        super().__init__(
            placeholder="select a Relic type",
            options=options
        )

    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)



class fishingSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Anchovies",
                description="just a regular anchovy"
            ),
            discord.SelectOption(
                label="Anglerfish",
                description="just a regular anglerfish"
            ),
            discord.SelectOption(
                label="Bass",
                description="just a regular bass"
            ),
            discord.SelectOption(
                label="beetle",
                description="just a regular beetle"
            ),
            discord.SelectOption(
                label="bear meat",
                description="just a regular bear meat"
            ),
            discord.SelectOption(
                label="corpseworm",
                description="just a regular corpseworm"
            ),
            discord.SelectOption(
                label="crab",
                description="just a regular crab"
            ),
            discord.SelectOption(
                label="Earthworm",
                description="just a regular earthworm"
            ),
            discord.SelectOption(
                label="Eel",
                description="just a regular eel"
            ),  
            discord.SelectOption(
                label="Giant Squid",
                description="just a regular giant squid"
            ),
            discord.SelectOption(
                label="Goldfish",
                description="just a regular goldfish"
            ),
            discord.SelectOption(
                label="Grasshopper",
                description="just a regular grasshopper"
            ),
            discord.SelectOption(
                label="Herringbone",
                description="just a regular herringbone"
            ),
            discord.SelectOption(
                label="Iceworm",
                description="just a regular iceworm"
            ),
            discord.SelectOption(
                label="Jellyfish",
                description="just a regular jellyfish"
            ),
            discord.SelectOption(
                label="lobster",
                description="just a regular lobster"
            ),
            discord.SelectOption(
                label="mackerel",
                description="just a regular mackerel"
            ),
            discord.SelectOption(
                label="Manta Ray",
                description="just a regular manta ray"
            ),
            discord.SelectOption(
                label="Orca",
                description="just a regular orca"
            ),
            discord.SelectOption(
                label="Polar Bear Meat",
                description="just a regular polar bear meat"
            ),
            discord.SelectOption(
                label="Sandworm",
                description="just a regular sandworm"
            ),
            discord.SelectOption(
                label="Sardine",
                description="just a regular sardine"
            ),
            discord.SelectOption(
                label="Scallop",
                description="just a regular scallop"
            ),
            discord.SelectOption(
                label="Sea Turtle",
                description="just a regular sea turtle"
            ),
            discord.SelectOption(
                label="Shark",
                description="just a regular shark"
            ),
        ]

        super().__init__(
            placeholder="select a fish/meat/Bait type",
            options=options
        )

    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)

class cookingSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Cooked Anchovies",
                description="just a regular cooked anchovy"
            ),
            discord.SelectOption(
                label="Cooked Anglerfish",
                description="just a regular cooked anglerfish"
            ),
            discord.SelectOption(
                label="Cooked Bass",
                description="just a regular cooked bass"
            ),
            discord.SelectOption(
                label="Cooked Roast",
                description="just a regular cooked Roast"
            ),
            discord.SelectOption(
                label="Cooked Eel",
                description="just a regular cooked eel"
            ),
            discord.SelectOption(
                label="Cooked Giant Squid",
                description="just a regular Cooked Giant Squid"
            ),
            discord.SelectOption(
                label="Cooked Lobster",
                description="just a regular Cooked Lobster"
            ),
            discord.SelectOption(
                label="Cooked Mackerel",
                description="just a regular Cooked Mackerel"
            ),
            discord.SelectOption(
                label="Cooked Manta Ray",
                description="just a regular Cooked Manta Ray"
            ),  
            discord.SelectOption(
                label="Cooked Orca",
                description="just a regular Cooked Orca"
            ),
            discord.SelectOption(
                label="Cooked Sardine",
                description="just a regular Cooked Sardine"
            ),
            discord.SelectOption(
                label="Cooked Sea Turtle",
                description="just a regular Cooked Sea Turtle"
            ),
            discord.SelectOption(
                label="Cooked Shark",
                description="just a regular Cooked Shark"
            ),
            discord.SelectOption(
                label="Cooked Squid",
                description="just a regular Cooked Squid"
            ),
            discord.SelectOption(
                label="Cooked Trout",
                description="just a regular Cooked Trout"
            ),
            discord.SelectOption(
                label="Cooked Tuna",
                description="just a regular Cooked Tuna"
            ),
            discord.SelectOption(
                label="Cooked Bear Roast",
                description="just a regular Cooked Bear Roast"
            ),
        ]

        super().__init__(
            placeholder="select a pet food type",
            options=options
        )


    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)


class poT1Select(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Cooking Potion",
                description="just a regular Cooking Potion"
            ),
            discord.SelectOption(
                label="Crafting Potion",
                description="just a regular Crafting Potion"
            ),
            discord.SelectOption(
                label="Mining Potion",
                description="just a regular Mining Potion"
            ),
            discord.SelectOption(
                label="Fishing Potion",
                description="just a regular Fishing Potion"
            ),
            discord.SelectOption(
                label="Smithing Potion",
                description="just a regular Smithing potion"
            ),
            discord.SelectOption(
                label="Spellbinding Potion",
                description="just a regular SpellBinding"
            ),
            discord.SelectOption(
                label="Taskmaster's Brew",
                description="just a regular Taskmaster's Brew"
            ),
            discord.SelectOption(
                label="Woodcutting Potion",
                description="just a regular Woodcutting potion"
            ),
            
        ]

        super().__init__(
            placeholder="select a T1 Potion",
            options=options
        )


    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)


class poT2Select(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Angler's Elixir",
                description="just a regular Angler's Elixir"
            ),
            discord.SelectOption(
                label="Arcanist's Wraith",
                description="just a regular Arcanist Wraith"
            ),
            discord.SelectOption(
                label="Artisan's Syrup",
                description="ps"
            ),
            discord.SelectOption(
                label="Backlash Balm",
                description="ps"
            ),
            discord.SelectOption(
                label="Berserker Potion",
                description="ps"
            ),
            discord.SelectOption(
                label="Blacksmith's stout",
                description="ps"
            ),
            discord.SelectOption(
                label="Chef's kiss",
                description="ps"
            ),
            discord.SelectOption(
                label="Concentrated Elixir",
                description="ps"
            ),
            discord.SelectOption(
                label="Divine Clarity",
                description="ps"
            ),  
            discord.SelectOption(
                label="Duelist's Draft",
                description="ps"
            ),
            discord.SelectOption(
                label="Imbuer's Wine",
                description="ps"
            ),
            discord.SelectOption(
                label="Lumberjack's Ale",
                description="ps"
            ),
            discord.SelectOption(
                label="Prospector's Brew",
                description="ps"
            ),
            discord.SelectOption(
                label="Spellpower Potion",
                description="ps"
            ),
            discord.SelectOption(
                label="Stonebound Salve",
                description="ps"
            ),
            discord.SelectOption(
                label="Titan's Strength",
                description="ps"
            ),

        ]

        super().__init__(
            placeholder="select a T2 Potion",
            options=options
        )


    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)


class poT3Select(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Antidote",
                description="ps"
            ),
            discord.SelectOption(
                label="Arctic Potion",
                description="ps"
            ),
            discord.SelectOption(
                label="Assasin's Tonic",
                description="ps"
            ),
            discord.SelectOption(
                label="Auric Bloom",
                description="ps"
            ),
            discord.SelectOption(
                label="Cloudwalk Potion",
                description="ps"
            ),
            discord.SelectOption(
                label="Dance of the Undead",
                description="ps"
            ),
            discord.SelectOption(
                label="Death's Rally",
                description="ps"
            ),
            discord.SelectOption(
                label="Distilled Extract",
                description="ps"
            ),
            discord.SelectOption(
                label="Featherwalk Potion",
                description="ps"
            ),
            discord.SelectOption(
                label="Forsworn Focus",
                description="ps"
            ),
            discord.SelectOption(
                label="Frostskin Potion",
                description="ps"
            ),
            discord.SelectOption(
                label="Gilded Transmutation",
                description="ps"
            ),
            discord.SelectOption(
                label="Golem's Power",
                description="ps"
            ),
            discord.SelectOption(
                label="Guardian's Bulwark",
                description="ps"
            ),
            discord.SelectOption(
                label="Life Elixir",
                description="ps"
            ),
            discord.SelectOption(
                label="Liquid Grace",
                description="ps"
            ),
            discord.SelectOption(
                label="Midas Brew",
                description="ps"
            ),
            discord.SelectOption(
                label="Mirrorback Brew",
                description="ps"
            ),
            discord.SelectOption(
                label="Provocation potion",
                description="ps"
            ),
            discord.SelectOption(
                label="Quietus",
                description="ps"
            ),
            discord.SelectOption(
                label="Sanguine Oath",
                description="ps"
            ),
            discord.SelectOption(
                label="Scavenger's Balm",
                description="ps"
            ),
            discord.SelectOption(
                label="Strigoi's Covenant",
                description="ps"
            ),
            discord.SelectOption(
                label="Vampirism Potion",
                description="ps"
            ),
           
        ]

        super().__init__(
            placeholder="select a t3 Potion",
            options=options
        )


    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)



class spellSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Book",
                description="just a regular Book"
            ),
            discord.SelectOption(
                label="Consume Tome",
                description="just a regular Consume Tome"
            ),
            discord.SelectOption(
                label="Inferno Tome",
                description="just a regular Inferno Tome"
            ),
            discord.SelectOption(
                label="Blizzard Tome",
                description="just a regular Blizzard Tome"
            ),
            discord.SelectOption(
                label="Magic Essence",
                description="Some Magical Essence! Be careful!"
            ),
            
        ]

        super().__init__(
            placeholder="make a selection",
            options=options
        )


    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)



class miscSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Pine Logs",
                description="just a regular pine log"
            ),
            discord.SelectOption(
                label="birch Logs",
                description="just a regular birch log"
            ),
            discord.SelectOption(
                label="Dead Logs",
                description="just a regular dead log"
            ),
            discord.SelectOption(
                label="apple Logs",
                description="just a regular apple log"
            ),
            discord.SelectOption(
                label="chesnut Logs",
                description="just a regular chesnut log"
            ),
            discord.SelectOption(
                label="oak Logs",
                description="just a regular oak log"
            ),
            discord.SelectOption(
                label="maple Logs",
                description="just a regular maple log"
            ),
            discord.SelectOption(
                label="olive Logs",
                description="just a regular olive log"
            ),
            discord.SelectOption(
                label="stinkwood Logs",
                description="just a regular stinkwood log"
            ),  
            discord.SelectOption(
                label="willow Logs",
                description="just a regular willow log"
            ),
            discord.SelectOption(
                label="palm Logs",
                description="just a regular palm log"
            ),
            discord.SelectOption(
                label="magic Logs",
                description="just a regular magic log"
            ),
            discord.SelectOption(
                label="pear Logs",
                description="just a regular pear log"
            ),
            discord.SelectOption(
                label="lime Logs",
                description="just a regular lime log"
            ),
            discord.SelectOption(
                label="ironbark Logs",
                description="hey! what are you doing in here, go Back!"
            ),
        ]

        super().__init__(
            placeholder="something",
            options=options
        )


    async def callback(self, interaction: discord.Interaction):
        spl = self.values[0] 
        await interaction.response.send_message(content="Amount",view=amView(spl) , ephemeral=True)






@bot.tree.command(name="testing", description="leep")
async def int(interaction: discord.Interaction):
    await interaction.response.send_message("msg sent")







@bot.tree.command(name="order", description="lunch the order embed")
@commands.has_permissions(administrator=True)
async def order(interaction: discord.Interaction):
    embed = discord.Embed(title="Starlight Ordering System", description="Hello there! welcome to our market \nBefore placing your order, please consider reading the below information: \n\nplaceholder text\n\nYou will be noticed in ;; or in your order channel once it's ready.\n\nthank you for your time!\n__**Management team**__", color=discord.Color.blue())
    embed.set_footer(text="Your satisfaction is our priority!", icon_url=interaction.client.user.display_avatar.url)  # footer icon URL
    embed.set_thumbnail(url=interaction.guild.icon.url)  # logo URL
    embed.set_image(url="https://cdn.discordapp.com/attachments/1445102881916321863/1445102945459900467/ea1d777b974898f67919ef904f12c3f4_1.jpg?ex=6a512a7e&is=6a4fd8fe&hm=9129a54876fa72fe3b92ebbdaabca85f0af9a55fc6f7e16080b169e895e7c2c1&")  # footer URL
    
    await interaction.response.send_message(embed=embed, view=ODView())
    print("\norder command excuted")



 

try:
    bot.run('MTQ0MzQ4ODc5MTg5MjQ1OTU3MA.GD-p6X.pWulrox9a455jC8Sch-gPrglAnVonRPkZBldJ4')
except socket.gaierror:
    print("Network error: no internet connection / or your internet connection is not stable / proxy settings are not configured properly")
except Exception as e:
    print(f"An error occurred: {e}")
