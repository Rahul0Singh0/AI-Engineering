from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

print(os.getenv("GEMINI_API_KEY"))

try:
    print("Starting")
    client = genai.Client()

    stream = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="Explain how AI works in a few words"
    )

    print(stream)

    print("Success")

except Exception as error:
    print("Error below")
    print(error)