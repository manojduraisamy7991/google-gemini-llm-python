from google import genai
from dotenv import load_dotenv
load_dotenv()

#google llm
client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash",
    input="Explain python in simple words"
)

print(interaction.output_text)