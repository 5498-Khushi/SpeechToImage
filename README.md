# Speech-to-Image Generation

A Python-based Speech-to-Image application that converts spoken instructions into AI-generated images. Users can speak in different languages, and the system automatically transcribes the speech, understands its meaning, generates an English image prompt, and creates an image.

## Features

- Captures audio through a microphone.
- Supports multilingual speech transcription using Groq Whisper.
- Converts spoken text into detailed English image prompts using Google Gemini.
- Generates images using Cloudflare Workers AI (FLUX).
- Automatically saves generated images in JPG format.
- Uses environment variables to protect API credentials.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SpeechRecognition | Microphone audio recording |
| PyAudio | Audio input |
| Groq Whisper | Speech-to-text transcription |
| Google Gemini | Image prompt generation |
| Cloudflare FLUX | AI image generation |
| Requests | API communication |
| Python-dotenv | Environment variable management |

## Project Workflow

1. **Speech Input:** Records the user's voice through the microphone.
2. **Speech-to-Text:** Groq Whisper converts the audio into text.
3. **Prompt Generation:** Google Gemini understands the transcription and generates a detailed English image prompt.
4. **Image Generation:** Cloudflare FLUX generates an image using the prompt.
5. **Image Saving:** The generated image is saved automatically in the project directory.

## Project Structure

```text
SpeechToImage/
│
├── main.py
├── record_audio.py
├── speech_to_text.py
├── prompt_generator.py
├── image_generator.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

Generated images are saved in the project directory with unique filenames.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd SpeechToImage
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API credentials

Create a `.env` file in the project directory and add:

```env
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id
CLOUDFLARE_API_TOKEN=your_cloudflare_api_token
```

Replace the placeholders with your own API credentials.

### 6. Run the application

```bash
python main.py
```

Speak into your microphone and wait for the generated image to be saved.

## Output

The application generates an image based on the meaning of the user's spoken input and saves it as a JPG file.

## Note

- An active internet connection is required for API communication.
- API credentials must be configured before running the application.
- Speech recognition accuracy may vary depending on language, pronunciation, background noise, and audio quality.
- Image generation depends on Cloudflare Workers AI availability and applicable account limits.

## Author

Developed as a Python project demonstrating the integration of speech recognition, large language models, and AI image generation.