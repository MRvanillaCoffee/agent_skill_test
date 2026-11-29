from dotenv import load_dotenv
from google import genai

load_dotenv()  # Loads variables from .env into the environment

client = genai.Client()  # Automatically picks up GEMINI_API_KEY

response = client.models.generate_content(
    model="gemma-4-31b-it",
    contents="Explain how AI works in a few words",
)
print(response.text)