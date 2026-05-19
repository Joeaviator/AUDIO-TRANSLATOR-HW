import random
import speech_recognition as sr
import pyttsx3
from googletrans import Translator


def setup_tts():
    """Initialize text-to-speech engine and return it."""
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 150)
        engine.setProperty("volume", 0.9)
        return engine
    except Exception as exc:
        print("⚠️  TTS unavailable:", exc)
        return None


def speak(engine, text, language="en"):
    """Speak text with the engine, or print fallback text."""
    if engine:
        try:
            voices = engine.getProperty("voices")
            if language == "en" or len(voices) == 1:
                engine.setProperty("voice", voices[0].id)
            else:
                engine.setProperty("voice", voices[1].id)
            engine.say(text)
            engine.runAndWait()
        except Exception:
            print(f"🔊 [AUDIO]: {text}")
    else:
        print(f"🔊 [AUDIO]: {text}")


def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            text = recognizer.recognize_google(audio, language="en-US")
            print(f"User said: {text}")
            return text
        except sr.UnknownValueError:
            print("I did not understand that.")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
    return ""


def translate_text(text, target_language):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"Translated Text: {translation.text}")
    return translation.text


def language_options():
    print("Available languages:")
    print("1. French (fr)")
    print("2. Spanish (es)")
    print("3. German (de)")
    print("4. Italian (it)")
    print("5. Chinese (zh-cn)")
    return input("Choose target language (enter code): ").strip().lower()


def get_samples():
    return [
        "Hello! I am your computer!",
        "Python is awesome!",
        "This is AI speaking!",
        "Welcome to the future!"
    ]


def main():
    engine = setup_tts()
    speak(engine, "Hello! I am your translator. Please speak something in English.")

    text = speech_to_text()
    if text:
        target_language = language_options()
        translated_text = translate_text(text, target_language)
        speak(engine, translated_text, target_language)
        speak(engine, "Translation complete. Goodbye!", "en")

    print("🤖 AI VOICE LAB")
    print("===============")

    if engine:
        print("✅ Voice ready! Try typing something...")
    else:
        print("⚠️  No audio engine available, but you can still use text mode.")

    speak(engine, "Hello! Type something for me to say!", "en")

    while True:
        text = input("\n🗣️ You: ").strip()
        if text.lower() == 'exit':
            speak(engine, "Goodbye!", "en")
            break
        elif text.lower() == 'sample':
            phrase = random.choice(get_samples())
            print(f"💬 {phrase}")
            speak(engine, phrase, "en")
        elif text:
            speak(engine, text, "en")
        else:
            print("Type 'sample' for ideas or 'exit' to quit")


if __name__ == "__main__":
    main()
