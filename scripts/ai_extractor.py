import os
import json
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_candidate_details(resume_text):

    prompt = f"""
    Extract candidate information from the resume.

    Return valid JSON with exactly these fields:
    name, email, phone, education, college,
    skills, projects, experience, cgpa.

    Rules:
    - Never invent information.
    - Missing values must be "Not Available".
    - Skills and projects must be arrays.
    - All other fields must be strings.
    - Preserve the actual information from the resume.

    RESUME:
    {resume_text}
    """

    for attempt in range(1, 4):

        try:
            print(f"Gemini API attempt {attempt}/3...")

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.1
                )
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            result = json.loads(response.text.strip())

            print("Gemini extraction successful!")

            return result

        except Exception as error:

            print(f"Attempt {attempt} failed: {error}")

            if attempt < 3:
                wait_time = 2 ** attempt
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)

            else:
                print("All Gemini API attempts failed.")
                return None


if __name__ == "__main__":

    sample_text = """
    Name: Sample Candidate
    Email: candidate@example.com
    Phone: 9876543210
    Education: B.Tech
    College: Sample University
    Skills: Python, SQL
    Projects: Machine Learning
    Experience: Fresher
    CGPA: 8.2
    """

    details = extract_candidate_details(sample_text)

    if details:
        print(json.dumps(details, indent=4))