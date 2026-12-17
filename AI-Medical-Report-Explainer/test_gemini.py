
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key NOT found!")
    exit()

client = genai.Client(api_key=api_key)

interaction = client.interactions.create(
    model="models/gemini-3.8-flash",
    input="Explain glucose in one simple sentence."
)

print(interaction.steps[-1])
