import speech_recognition as sr

recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = False
recognizer.pause_threshold = 2

def record_audio():
    try:
        with sr.Microphone() as source:
            print("Speak now...")
            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(
                source,
            )

        print("Recording completed!")

        with open("test_recording.wav", "wb") as file:
            file.write(audio.get_wav_data())

        return audio
    except sr.UnknownValueError:
        print("Error: Could not understand the audio.")
        return None

    except OSError as e:
        print("Microphone Error:", e)
        return None

    except Exception as e:
        print("Unexpected Error:", e)
        return None