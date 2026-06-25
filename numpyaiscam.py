import discord 
from discord import app_commands
import numpy as np
token ="your_discord_token_here"
intents=discord.Intents.default()
intents.members =True
intents.message_content=True
bot = discord.Client(intents=intents)
def translate_to_numbers(text):
    f1 = 1 if ("http" in text or ".com" in text) else 0
    scam_list = ["free", "nitro", "gift", "click", "win"]
    f2 = 1 if any(word in text.lower() for word in scam_list) else 0
    f3 = 1 if (text.isupper() and len(text) > 5) else 0
    safe_list = [
        "mom", "dad", "family", "brother", "sister", "homework", "study", 
        "university", "logic", "algiers", "dz", "thanks", "merci", "sahite", 
        "cool", "game", "play", "tomorrow", "yesterday", "professor", 
        "math", "analysis", "coding", "python", "error", "help", "please"
    ]
    f4 = 1 if any(word in text.lower() for word in safe_list) else 0
    return np.array([[f1, f2, f3, f4]])
agent_weight = np.load('w_hidden.npy')
agent_bias = np.load('b_hidden.npy')
boss_weight = np.load('w_boss.npy')
boss_bias = np.load('b_boss.npy')
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    input_vector = translate_to_numbers(message.content)
    z_h = (input_vector @ agent_weight) + agent_bias
    a_h = 1 / (1 + np.exp(-z_h))
    z_b = (a_h @ boss_weight) + boss_bias
    prediction = 1 / (1 + np.exp(-z_b))
    if prediction[0, 0] > 0.8:
        await message.delete()
        await message.channel.send(f"⚠️ {message.author.mention}, AI detected a potential scam/malicious link. Message removed.")
        print(f"AI blocked a message with {prediction[0, 0]*100:.2f}% confidence.")
bot.run(token)