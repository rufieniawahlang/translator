"""
===========================================
English to Hindi Voice Translator
===========================================

Features:
1. Listens to English speech
2. Converts speech to text
3. Translates English -> Hindi
4. Speaks Hindi translation
5. Displays both languages
6. Stops when user says "exit"

Author: Your Name
"""

import os
import tempfile

import numpy as np
import sounddevice as sd
import soundfile as sf
import speech_recognition as sr

from deep_translator import GoogleTranslator
from gtts import gTTS
from playsound import playsound


# -----------------------------
# Configuration
# -----------------------------

SAMPLE_RATE = 16000
DURATION = 6


recognizer = sr.Recognizer()


# -----------------------------
# Record Voice
# -----------------------------
def record_audio():

    print("\nListening...")

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
    )

    sd.wait()

    temp_wav = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".wav"
    )

    sf.write(temp_wav.name, audio, SAMPLE_RATE)

    return temp_wav.name


# -----------------------------
# Speech Recognition
# -----------------------------
def speech_to_text(wav_file):

    with sr.AudioFile(wav_file) as source:

        audio = recognizer.record(source)

    try:

        text = recognizer.recognize_google(
            audio,
            language="en-US"
        )

        return text

    except sr.UnknownValueError:

        print("Speech not recognized.")

        return None

    except sr.RequestError:

        print("No internet connection.")

        return None


# -----------------------------
# Translation
# -----------------------------
def translate_text(text):

    try:

        translated = GoogleTranslator(
            source="en",
            target="hi"
        ).translate(text)

        return translated

    except Exception:

        print("Translation failed.")

        return None


# -----------------------------
# Hindi Speech
# -----------------------------
def speak_hindi(text):

    try:

        tts = gTTS(
            text=text,
            lang="hi"
        )

        temp_mp3 = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp3"
        )

        tts.save(temp_mp3.name)

        playsound(temp_mp3.name)

        os.remove(temp_mp3.name)

    except Exception as e:

        print("Speech error:", e)


# -----------------------------
# Main Program
# -----------------------------
def main():

    print("=" * 60)
    print("English → Hindi Voice Translator")
    print("Say 'exit' to stop.")
    print("=" * 60)

    while True:

        try:

            wav_file = record_audio()

            english = speech_to_text(wav_file)

            os.remove(wav_file)

            if english is None:
                continue

            print("\nEnglish:")
            print(english)

            if english.lower() == "exit":
                print("Goodbye!")
                break

            hindi = translate_text(english)

            if hindi is None:
                continue

            print("\nHindi:")
            print(hindi)

            speak_hindi(hindi)

        except KeyboardInterrupt:

            print("\nProgram stopped.")

            break

        except Exception as e:

            print("Unexpected Error:", e)


if __name__ == "__main__":
    main()