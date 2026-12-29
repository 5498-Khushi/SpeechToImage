import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client=genai.Client(api_key=api_key)

def generate_image_prompt(transcribed_text):
    try:
        response=client.models.generate_content(
            model="gemini-3.5-flash",
            contents=f"""
            You are an expert image prompt generator.

            Understand the following speech transcription,
            regardless of its language.

            Convert it into a detailed English prompt
            suitable for AI image generation.

            Preserve the original meaning and details.
            Do not add unrelated objects or events.

            Return only the final English image prompt.

            User's speech: {transcribed_text}
            """
        )
        if not response.text:
            print("Gemini returned an empty response.")
            return None
        return response.text
    except Exception as e:
        print(f"Prompt generation error: {e}")
        return None
