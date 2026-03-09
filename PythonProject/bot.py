# bot.py
from calendar import month

import discord
from dotenv import load_dotenv
from discord.ext import commands, tasks
import random
import datetime
import asyncio
import os
import time
load_dotenv()

TOKEN = ""
channel_id =
#TOKEN = os.getenv('DISCORD_TOKEN')
# GUILD = os.getenv('DISCORD_GUILD')
# print(GUILD)

#ideally this is replaced to fetch the token from .env, but in the meantime this is functional

bot = commands.Bot(command_prefix=commands.when_mentioned_or("!"), intents=discord.Intents.all())

index = [1,28, 31,64]
dialogueIndex = [0,17, 19,32]

def save_count(count):
    with open("data", "w") as f:
        f.write(str(count))

def load_count(currentline=0):
    target = 0
    with open("data", "r", encoding="utf-8") as file:
        for line in file:
            if currentline == target:
                return int(line.strip())
            else:
                currentline += 1

def getFunFact(num):
    if num == -1:
        lineNum = random.randint(index[0],index[1])
    else:
        lineNum = num
    currentline = 0
    with open("proboscismedia.txt", "r", encoding="utf-8") as file:
        for line in file:
            if currentline == lineNum:
                return line.strip()
            else:
                currentline += 1

def getImage(num):
    if num == -1:
        lineNum = random.randint(index[2], index[3])
    else:
        lineNum = num
    currentline = 0
    with open("proboscismedia.txt", "r", encoding="utf-8") as file:
        for line in file:
            if currentline == lineNum:
                return line.strip()
            else:
                currentline += 1

def getDialogue(num, piece):
    if num == -1:
        if piece == 0:
            lineNum = random.randint(dialogueIndex[0], dialogueIndex[1])
        else:
            lineNum = random.randint(dialogueIndex[2], dialogueIndex[3])
    else:
        lineNum = num
    currentline = 0
    with open("dialoguespice", "r", encoding="utf-8") as file:
        for line in file:
            if currentline == lineNum:
                return line.strip()
            else:
                currentline += 1

@bot.event
async def on_ready():

    print(f'{bot.user} has connected to Discord in the following Servers:')
    for guild in bot.guilds:
        print(guild)

    await morning_monkey(load_count())

@bot.event
async def on_message(message): #runs whenever a message is sent to the server
    if message.author == bot.user:
        return #prevents bot from responding to itself, and therefore from forming an endless chain

    await bot.process_commands(message)

    if message.author.id == : #if the user who sends a message is Nico, it reacts
        await message.add_reaction("🫃")

    if 'proboscis' in message.content.lower() or 'monke' in message.content.lower(): #if the message has desired text inside it, proceeds
        diceroll = random.randint(1, 3)
        if '!p' in message.content.lower():
            return

        if 'thank' in message.content.lower() or 'image' in message.content.lower() or 'fact' in message.content.lower():
            if 'thank' in message.content.lower():
                await message.add_reaction("👍")
                if diceroll == 3 or diceroll == 2:
                    await message.add_reaction("🐒")  # reacts to message received with chosen emoji
            if 'image' in message.content.lower():
                await message.channel.send(getImage(-1))
            if 'fact' in message.content.lower():
                await message.channel.send(getFunFact(-1))
        else:
            if diceroll == 1:
                await message.add_reaction("🐒") #reacts to message received with chosen emoji
            elif diceroll == 2:
                await message.channel.send(getFunFact(-1))
            else:
                await message.channel.send(getImage(-1))

    if 'test' in message.content.lower():
        dayCount = 0
        while dayCount <= 2:
            await message.channel.send(f'{getDialogue(-1, 0)}, today is day {dayCount+1} today\'s proboscis monkey of the day is this {getDialogue(-1,1)}')
            await message.channel.send(getImage(index[2]+dayCount))
            dayCount += 1


@bot.command()
async def proboscisPing(ctx: commands.Context) -> None:
    await ctx.send(f"> Ze Proboscis Ping is {round(bot.latency * 1000)}ms")


@bot.command()
async def proboscisImage(ctx: commands.Context) -> None:
    await ctx.send(getImage(-1)) #gets a singular, random image from the txt file and sends it
@bot.command()
async def proboscisImages(ctx: commands.Context) -> None:
    pictureNum = index[2] #gets all images from the txt file in a row and sends them
    while pictureNum <= index[3]:
        await ctx.send(getImage(pictureNum))
        pictureNum +=1


@bot.command()
async def proboscisFact(ctx: commands.Context) -> None:
    await ctx.send(getFunFact(-1)) #gets a singular, random fun fact and sends it
@bot.command()
async def proboscisFacts(ctx: commands.Context) -> None:
    factNum = index[0]  # gets all facts from the txt file in a row and sends them
    while factNum <= index[1]:
        await ctx.send(getFunFact(factNum))
        factNum += 1

async def morning_monkey(dayCount):

    now = datetime.datetime.now()
    then = now + datetime.timedelta(days=1)
    then.replace(hour=8, minute=0, second=0, microsecond=0)
    wait_time = (then - now).total_seconds()

    await asyncio.sleep(wait_time)

    channel = bot.get_channel(channel_id)
    if channel:
        await channel.send(
            f'{getDialogue(-1, 0)}, today is day {dayCount + 1} of daily monkey pics, and today\'s proboscis monkey of the day is this {getDialogue(-1, 1)}')
        await channel.send(getImage(index[2] + dayCount))
        dayCount += 1
        save_count(dayCount)

    await morning_monkey(dayCount)

#maybe add a birthday function, just sends a custom message on the bots birthday
#First message was on March 3rd 4:50pm (2026)

bot.run(TOKEN)