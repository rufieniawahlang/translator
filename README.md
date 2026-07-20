# translator
# English → Hindi Voice Translator

## Features

- English speech input
- Speech Recognition
- English to Hindi Translation
- Hindi Voice Output
- Continuous Listening
- Stops on "exit"
- Beginner Friendly
- Windows Compatible

---

## Installation

Clone or download the project.

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python translator.py
```

Speak into your microphone.

Example

You say:

Hello, how are you?

Program prints

English

Hello, how are you?

Hindi

नमस्ते, आप कैसे हैं?

Then it speaks the Hindi translation.

Say

exit

to close the application.

---

## Libraries Used

SpeechRecognition

Converts speech to English text.

deep-translator

Translates English into Hindi.

gTTS

Converts Hindi text into speech.

playsound

Plays the generated MP3.

sounddevice

Records audio from the microphone.

soundfile

Writes WAV files.

---

## Requirements

Internet connection is required because

- Google Speech Recognition
- Google Translate
- Google Text-to-Speech

are online services.

---

## Supported OS

Windows

Python 3.10+
