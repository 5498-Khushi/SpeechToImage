import os
from dotenv import load_dotenv
from groq import Groq
import io

load_dotenv()

api_key=os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client=Groq(api_key=api_key)

def transcribe_audio(audio):
    try:
        audio_file = io.BytesIO(audio.get_wav_data())
        audio_file.name = "recording.wav"

        transcription = client.audio.transcriptions.create(
            model="whisper-large-v3",
            file=audio_file,
            prompt=""""Transcribe the audio exactly as spoken. Preserve the original language.
            The speaker may use Hindi, English, Marathi,
                or mix multiple languages in one sentence.

                Transcribe every spoken word accurately.
                Preserve English words in English and Hindi words
                in Devanagari script.
                Do not translate, summarize, or guess missing words."""
        )

        return transcription.text
    except Exception as e:
        print(f"Transcription error: {e}")
        return None    

