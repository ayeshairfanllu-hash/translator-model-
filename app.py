from flask import Flask, render_template, request, jsonify
import pytesseract
from PIL import Image
from googletrans import Translator
import emoji
import re

app = Flask(__name__)

translator = Translator()

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- CLEAN TEXT ----------------
def clean_text(text):
    if not text:
        return ""

    text = emoji.demojize(text)
    text = re.sub(r":([a-zA-Z0-9_]+):", r" \1 ", text)
    return text


# ---------------- TRANSLATE ----------------
@app.route("/translate", methods=["POST"])
def translate():
    try:
        data = request.get_json()

        text = data.get("text", "")
        lang = data.get("lang", "en")

        if text.strip() == "":
            return jsonify({"translated": "Please enter text"}), 400

        text = clean_text(text)

        translated = translator.translate(text, dest=lang)

        return jsonify({"translated": translated.text})

    except Exception as e:
        return jsonify({"translated": f"Error: {str(e)}"}), 500


# ---------------- IMAGE TO TEXT ----------------
@app.route("/image_to_text", methods=["POST"])
def image_to_text():
    try:
        if "image" not in request.files:
            return jsonify({"text": "No image uploaded"}), 400

        file = request.files["image"]
        img = Image.open(file.stream)

        text = pytesseract.image_to_string(img)

        return jsonify({"text": text.strip() if text.strip() else "No text found"})

    except Exception as e:
        return jsonify({"text": f"Error: {str(e)}"}), 500


# ---------------- IMPORTANT FIX FOR RUN ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)