from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Reply with exactly: API WORKING"
    )

    print("SUCCESS:", response.text)

except Exception as error:
    print("\nAPI CONNECTION FAILED:")
    print("Error type:",type(error).__name__)
    print("Full error:",repr(error))