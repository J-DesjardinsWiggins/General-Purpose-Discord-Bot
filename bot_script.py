import discord
from dotenv import load_dotenv
from os import getenv
from random import choice

load_dotenv()

intents = discord.Intents.default()
intents.members = True
intents.presences = True

client = discord.Client(intents=intents)

BOT_TOKEN = getenv("BOT_TOKEN")
SERVER_ID = int(getenv("SERVER_ID"))
ROLE_1_ID = int(getenv("ROLE_1_ID"))
ROLE_2_ID = int(getenv("ROLE_2_ID"))

# 1 member in a VC gets role_1 while rest in a VC get role_2
@client.event
async def on_ready():
  server = client.get_guild(SERVER_ID)

  role_1 = server.get_role(ROLE_1_ID)
  role_2 = server.get_role(ROLE_2_ID)

  selection_msg = getenv("SELECTION_MSG")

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
    await client.close()
    return

  selected_member = choice(possible_members)  # server.get_member(MEMBER_ID) if testing on specific member

  await selected_member.add_roles(role_1)
  for member in possible_members:
    if member == selected_member:
      continue
    
    await member.add_roles(role_2)

  try:
    await selected_member.send(selection_msg)

  except:
    print("Could not send message.")

  await client.close()

client.run(BOT_TOKEN)