from record_audio import record_audio
from speech_to_text import transcribe_audio
from prompt_generator import generate_image_prompt
from image_generator import generate_image

from datetime import datetime

audio = record_audio()
if audio is None:
    print("Audio recording failed. Please try again.")
    exit()

text = transcribe_audio(audio)
if text is None:
    print("Could not transcribe audio. Please try again.")
    exit()
print("\nTranscribed Text:", text)

prompt = generate_image_prompt(text)
if prompt is None:
    print("Could not generate image prompt. Please try again.")
    exit()
print("\nGenerated Image Prompt:", prompt)

image = generate_image(prompt)
if image is None:
    print("Image generation failed. Please try again.")
    exit()

filename = datetime.now().strftime("generated_%Y%m%d_%H%M%S.jpg")

try:
    with open(filename, "wb") as file:
        file.write(image)

    print("\nImage saved successfully:", filename)

except OSError as e:
    print(f"Error saving image: {e}")