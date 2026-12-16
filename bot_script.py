import discord
import random
from discord.ext import commands
from dotenv import load_dotenv
from os import getenv
try:
  import options
except:
  import default_options as options

load_dotenv()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True

bot = commands.Bot(command_prefix="w ", intents=intents)

BOT_TOKEN = getenv("BOT_TOKEN")
BOT_OWNER = int(getenv("BOT_OWNER"))
SERVER_ID = int(getenv("SERVER_ID"))
ROLE_1_ID = int(getenv("ROLE_1_ID"))
ROLE_2_ID = int(getenv("ROLE_2_ID"))

# 1 member in a VC gets role_1 while rest in a VC get role_2
@bot.command()
async def select(ctx: commands.Context):
  server = bot.get_guild(SERVER_ID)
  
  role_1 = server.get_role(ROLE_1_ID)
  role_2 = server.get_role(ROLE_2_ID)
  
  if BOT_OWNER != ctx.author.id and role_1 not in ctx.author.roles:
      raise commands.CommandError

  for member in server.members:
    if role_1 in member.roles:
      await member.remove_roles(role_1)
    if role_2 in member.roles:
      await member.remove_roles(role_2)

  possible_members = [
    member for member in server.members 
    if not member.bot and member.voice is not None
  ]

  if server is None or role_1 is None or role_2 is None or not possible_members:
    return

  selected_member = random.choice(possible_members)  # server.get_member(MEMBER_ID) if testing on specific member

  await selected_member.add_roles(role_1)
  for member in possible_members:
    if member == selected_member:
      continue
    
    await member.add_roles(role_2)

  try:
    await selected_member.send(options.SELECT_DM)
    await ctx.send(options.SELECT_MSG)

  except:
    await ctx.send(options.SELECT_DM_ERR_MSG)

# Remove role_1 and role_2 from all members
@bot.command()
async def unselect(ctx: commands.Context):
  server = bot.get_guild(SERVER_ID)
  
  role_1 = server.get_role(ROLE_1_ID)
  role_2 = server.get_role(ROLE_2_ID)
  
  if BOT_OWNER != ctx.author.id and role_1 not in ctx.author.roles:
      raise commands.CommandError

  for member in server.members:
    if role_1 in member.roles:
      await member.remove_roles(role_1)
    if role_2 in member.roles:
      await member.remove_roles(role_2)

  await ctx.send(options.UNSELECT_MSG)

@bot.event
async def on_command_error(ctx: commands.Context, error: commands.CommandError):
  await ctx.send(f"{options.CMD_ERR_MSG} {ctx.message.content}")
  print(f"{error}")
  return

bot.run(BOT_TOKEN)