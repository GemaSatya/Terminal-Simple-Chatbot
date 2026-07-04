import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("MODEL")
API_URL = os.getenv("API_URL")


def kirim_pesan(messages):
    """Mengirim daftar pesan ke API OpenRouter dan mengembalikan pesan balasan assistant (dict)."""
    response = requests.post(
        url=API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        data=json.dumps({
            "model": MODEL,
            "messages": messages,
            # "enabled": True  -> tetap menyalakan reasoning internal model
            # "exclude": True  -> reasoning TIDAK dikembalikan/ditampilkan (latent, tersembunyi)
            # "effort": "low"  -> membatasi porsi reasoning agar token & waktu lebih hemat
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
        print("\n[Error] Respons tidak sesuai format yang diharapkan:")
        print(hasil)
        return None

    return hasil["choices"][0]["message"]


def main():
    print("=" * 50)
    print(" Chatbot Sederhana (OpenRouter API)")
    print(" Ketik 'exit' atau 'quit' untuk keluar")
    print("=" * 50)

    messages = [
        {
            "role": "system",
            "content": (
                "Lakukan proses berpikir/analisis secara internal saja. "
                "Jangan tuliskan langkah-langkah penalaran, catatan, atau "
                "penjelasan proses berpikirmu. Balas HANYA dengan jawaban "
                "akhir yang singkat, padat, dan langsung ke intinya."
            )
        }
    ]

    while True:
        prompt = input("\nAnda: ").strip()

        if prompt.lower() in ("exit", "quit"):
            print("Sampai jumpa!")
            break

        if not prompt:
            continue

        messages.append({"role": "user", "content": prompt})

        print("Bot sedang berpikir...")
        balasan = kirim_pesan(messages)

        if balasan is None:
            messages.pop()
            continue

        konten = balasan.get("content")

        print(f"\nBot: {konten}")

        messages.append({
            "role": "assistant",
            "content": konten
        })


if __name__ == "__main__":
    if not API_KEY:
        print("PERINGATAN: OPENROUTER_API_KEY tidak ditemukan.")
        print("Pastikan file .env ada di folder yang sama dengan skrip ini")
        print("dan berisi baris: OPENROUTER_API_KEY=api_key_anda\n")
    else:
        main()