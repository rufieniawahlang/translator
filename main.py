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
import pygame


# -----------------------------
# Configuration
# -----------------------------

SAMPLE_RATE = 16000
DURATION = 6


recognizer = sr.Recognizer()

pygame.mixer.init(frequency=44100)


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
    """
    Convert Hindi text to speech and play it.
    """

    try:
        # Generate speech
        tts = gTTS(text=text, lang="hi")

        # Save to a temporary MP3 file
        temp_mp3 = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp3"
        )

        temp_mp3.close()

        tts.save(temp_mp3.name)

        # Play using pygame
        pygame.mixer.music.load(temp_mp3.name)
        pygame.mixer.music.play()

        # Wait until playback finishes
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        pygame.mixer.music.unload()

        os.remove(temp_mp3.name)

    except Exception as e:
        print("Speech Error:", e)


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
    try:
        main()
    finally:
        pygame.mixer.quit()