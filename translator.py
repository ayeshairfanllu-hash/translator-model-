import pytesseract
from PIL import Image
from googletrans import Translator
import pyttsx3
import emoji

# Tesseract OCR path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

translator = Translator()


# ---------------- EMOJI FIX FUNCTION ----------------
def convert_emojis(text):
    return emoji.demojize(text)


# ---------------- SPEAK FUNCTION ----------------
def speak(text, lang_code="en"):
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')

        if not voices:
            print("No voices found on this system.")
            return

        lang_map = {
            "en": "english",
            "ur": "urdu",
            "hi": "hindi",
            "fr": "french",
            "ar": "arabic"
        }

        selected_voice = None
        target_lang_name = lang_map.get(lang_code, "english").lower()

        for voice in voices:
            if target_lang_name in voice.name.lower():
                selected_voice = voice.id
                break

        if selected_voice:
            engine.setProperty('voice', selected_voice)
        else:
            engine.setProperty('voice', voices[0].id)

        engine.setProperty('rate', 145)
        engine.setProperty('volume', 1.0)

        print(f"\nAI is speaking: {text}")
        engine.say(text)
        engine.runAndWait()
        engine.stop()

    except Exception as e:
        print("Error in speaking:", e)


# ---------------- TEXT TRANSLATION ----------------
def text_translation():
    text = input("Enter text: ")
    lang = input("Enter target language code (ur, en, fr, hi, ar): ")

    try:
        text = convert_emojis(text)

        translated = translator.translate(text, dest=lang)
        print("\nTranslated Text:", translated.text)

        ask_speak = input("\nDo you want to hear this translation? (y/n): ")
        if ask_speak.lower() == 'y':
            speak(translated.text, lang)

    except Exception as e:
        print("Error:", e)


# ---------------- EMOJI TRANSLATION ----------------
def emoji_translation():
    text = input("Enter text with emojis: ")
    converted = convert_emojis(text)
    print("Result:", converted)


# ---------------- IMAGE TO TEXT ----------------
def image_to_text():
    path = input("Enter image path: ")

    try:
        img = Image.open(path)
        text = pytesseract.image_to_string(img)

        text = convert_emojis(text)

        print("\nExtracted Text:", text)

        lang = input("Translate extracted text to? (ur, en, hi, fr, ar): ")
        translated = translator.translate(text, dest=lang)

        print("Translated Result:", translated.text)

        ask_speak = input("\nDo you want to hear the result? (y/n): ")
        if ask_speak.lower() == 'y':
            speak(translated.text, lang)

    except Exception as e:
        print("Error:", e)


# ---------------- TEXT TO AUDIO ----------------
def text_to_audio():
    text = input("Enter text: ")

    print("\nSelect language for audio:")
    print("ur = Urdu | en = English | hi = Hindi | fr = French | ar = Arabic")

    target_lang = input("Enter language code: ").lower()

    try:
        text = convert_emojis(text)

        translated = translator.translate(text, dest=target_lang)

        print("\nOriginal:", text)
        print("Translated:", translated.text)

        speak(translated.text, target_lang)

    except Exception as e:
        print("Translation failed, speaking original text.")
        speak(text, "en")


# ---------------- MAIN MENU ----------------
while True:
    print("\n========================")
    print("   AI MULTI-TOOL MENU   ")
    print("========================")
    print("1. Text Translation")
    print("2. Emoji Translation")
    print("3. Image to Text (OCR)")
    print("4. Text to Audio")
    print("5. Exit")

    choice = input("\nSelect an option (1-5): ")

    if choice == "1":
        text_translation()
    elif choice == "2":
        emoji_translation()
    elif choice == "3":
        image_to_text()
    elif choice == "4":
        text_to_audio()
    elif choice == "5":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")