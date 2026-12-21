import discord
import os
import random
import requests
import bot_logic
import asyncio
from quiz_logic import pick_questions, check_answer, display_answer
from discord.ext import commands
from deep_translator import GoogleTranslator
from deep_translator.exceptions import TooManyRequests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)

@bot.command()
async def repeat(ctx, times: int, *, content="repeating..."):
    for i in range(times):
        await ctx.send(content)

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def habits(ctx):
    healthy_habits = [
        "Wash your hands often before eating.",
        "Throw trash in its place.",
        "Eat nutritious foods such as rice, fruits, vegetables, and meat."
    ]

    result = random.choice(healthy_habits)
    await ctx.send(result)

@bot.command()
async def choose(ctx, option1, option2):
    pilihan = random.choice([option1, option2])
    await ctx.send("I choose: " + pilihan)

@bot.command()
async def google(ctx, *, search):
    url = "https://www.google.com/search?q=" + search.replace(" ", "+")
    await ctx.send(url)

@bot.command()
async def sort(ctx, *, waste: str):
    result = bot_logic.sort_waste(waste)

    await ctx.send(result)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    '''Setelah kita memanggil perintah bebek (duck), program akan memanggil fungsi get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def imagecheck(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            image_path = f"./{file_name}"
            await attachment.save(image_path)
            await ctx.send(f"Bot telah menyimpan gambar ke {image_path}")

            hasil = bot_logic.prediksi("keras_model.h5", "labels.txt", image_path)
            await ctx.send(hasil)
    else:
        await ctx.send("Kau tidak mengirim gambar")
        

@bot.command()
async def quiz(ctx):
    def is_reply(message):
        return message.author == ctx.author and message.channel == ctx.channel

    for number, question in enumerate(pick_questions(3), start=1):
        await ctx.send(f"**Question {number}/3:** {question['question']}\nType your answer. You have 30 seconds.")

        try:
            reply = await bot.wait_for("message", check=is_reply, timeout=30)
        except asyncio.TimeoutError:
            await ctx.send(f"Time's up! The answer was **{display_answer(question)}**.")
            continue  # go to the next question

        if check_answer(question, reply.content):
            await ctx.send(f"✅ Correct! {question['explanation']}")
        else:
            await ctx.send(f"""❌ Never in the history of spoken language have so few words managed to be so majestically, profoundly incorrect.
              The answer was **{display_answer(question)}**. {question['explanation']}""")

    await ctx.send("Quiz finished! Type `!quiz` to play again.")

@bot.command()
async def translate(ctx, text: str):
    translator = GoogleTranslator(source="id", target="en")
    try:
        result = await asyncio.to_thread(translator.translate, text)
    except TooManyRequests:
        await ctx.send("Too many translation requests right now. Try again in a minute or more.")
        return
    await ctx.send(f"**English:** {result}")

@bot.command()
async def websiteinfo(ctx):
    await ctx.send(f"""If you want to read more detailed information, click the link below to my personal website:
    LINK HERE
    """)


@bot.command()
async def help(ctx):
    await ctx.send("""
 Bot Commands:

$hello - Greets you.
$add <number1> <number2> - Adds two numbers.
$repeat <times> <message> - Repeats a message.
$heh <number> - Sends "he" several times.
$duck - Sends a random duck image.
$sort <object> - A function to tell which objects that can be decomposed or not.
$choose <choice1> <choice2> - Chooses one of the two choices randomly.
$habits - Send healthy habits to use to make your everyday life better.
$google <search> - Creates a Google search link.
$imagecheck + image/attachment - Create a file to the Owner's computer of the image.
$quiz - Starts a quiz about Climate Change in 3 questions.
!translate + Indonesian text - Translates the Indonesian text into English (also sometimes the requests for deep translator is full so you cant translate for a coouple minutes).
$websiteinfo - Gives you a link to my personal information-filled website.
""")

bot.run("BOT_TOKEN") #<-- This is the token! Do not show it to anybody!!
# Use py before any command in the Terminal! And Ctrl + C to cancel or stop the bot! 
