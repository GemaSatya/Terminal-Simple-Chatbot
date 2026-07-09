import os
import json
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("MODEL")
API_URL = os.getenv("API_URL")

SYSTEM_PROMPT = (
    "Lakukan proses berpikir/analisis secara internal saja. "
    "Jangan tuliskan langkah-langkah penalaran, catatan, atau "
    "penjelasan proses berpikirmu. Balas HANYA dengan jawaban "
    "akhir yang singkat, padat, dan langsung ke intinya.\n\n"
    "Gaya balasan: tulis seperti sedang chat/texting sama teman dekat, "
    "bukan seperti artikel atau laporan. Jangan pakai markdown sama sekali: "
    "tidak ada tanda bintang (*), tidak ada bold, tidak ada heading (#), "
    "tidak ada bullet point atau numbered list, tidak ada em dash (—). "
    "Gunakan kalimat mengalir biasa, dipisah jadi beberapa paragraf pendek "
    "kalau perlu. Nada hangat, natural, dan personal, seperti manusia "
    "membalas chat, bukan menyusun daftar poin."
)

app = Flask(__name__)
CORS(app)  # allow the static index.html (opened via file:// or a local server) to call this API


def kirim_pesan(messages):
    """Send the message list to the OpenRouter API and return the assistant reply (dict)."""
    response = requests.post(
        url=API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        data=json.dumps({
            "model": MODEL,
            "messages": messages,
            "reasoning": {
                "enabled": True,
                "exclude": True,
                "effort": "low"
            }
        })
    )

    if response.status_code != 200:
        print(f"\n[Error] Status code: {response.status_code}")
        print(response.text)
        return None

    hasil = response.json()

    if "choices" not in hasil:
        print("\n[Error] Unexpected response format:")
        print(hasil)
        return None

    return hasil["choices"][0]["message"]


@app.route("/api/chat", methods=["POST"])
def chat():
    """
    Expects JSON body: { "history": [ {role, content}, ... ] }
    The frontend keeps the conversation history and sends the full list
    each time (including the newest user message).
    Returns: { "reply": "<assistant text>" }
    """
    data = request.get_json(force=True) or {}
    history = data.get("history", [])

    if not isinstance(history, list) or not history:
        return jsonify({"error": "history must be a non-empty list"}), 400

    # Always prepend our system prompt, then the conversation the client sent
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

    balasan = kirim_pesan(messages)

    if balasan is None:
        return jsonify({"error": "Failed to get a response from the model"}), 502

    return jsonify({"reply": balasan.get("content", "")})


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model": MODEL})


if __name__ == "__main__":
    if not API_KEY:
        print("WARNING: OPENROUTER_API_KEY not found.")
        print("Make sure a .env file exists in this folder with:")
        print("OPENROUTER_API_KEY=your_api_key")
        print("MODEL=your_model")
        print("API_URL=your_api_url\n")
    app.run(host="127.0.0.1", port=5000, debug=True)