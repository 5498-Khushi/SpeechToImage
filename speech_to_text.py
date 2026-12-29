import os
from dotenv import load_dotenv
from groq import Groq
import io

load_dotenv()

api_key=os.getenv("GROQ_API_KEY")

client=Groq(api_key=api_key)

def transcribe_audio(audio):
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


'''from record_audio import record_audio

audio = record_audio()
result = transcribe_audio(audio)
print("Transcripted text:", result)'''