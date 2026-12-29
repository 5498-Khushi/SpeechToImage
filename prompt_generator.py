import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=api_key)

def generate_image_prompt(transcribed_text):
    
    response=client.models.generate_content(
        model="gemini-3.6-flash",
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
    
    return response.text

