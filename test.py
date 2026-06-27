from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

try:
    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    print("Client Created")

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents="Hello"
    )

    print("Response Received")
    print(response.text)

except Exception as e:
    print("ERROR:")
    print(e)