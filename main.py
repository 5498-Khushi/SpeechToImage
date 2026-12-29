from record_audio import record_audio
from speech_to_text import transcribe_audio
from prompt_generator import generate_image_prompt
from image_generator import generate_image

from datetime import datetime

audio = record_audio()

text = transcribe_audio(audio)
print("\nTranscribed Text:", text)

prompt = generate_image_prompt(text)
print("\nGenerated Image Prompt:", prompt)

image = generate_image(prompt)

if image:
    filename = datetime.now().strftime("generated_%Y%m%d_%H%M%S.jpg")

    with open(filename, "wb") as file:
        file.write(image)

    print("\nImage saved successfully:", filename)