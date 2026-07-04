# Chatbot Sederhana (OpenRouter API)

Chatbot terminal sederhana berbasis Python yang terhubung ke [OpenRouter API](https://openrouter.ai/). Mendukung reasoning laten (proses berpikir model disembunyikan) sehingga output tetap singkat dan hemat token.

## Fitur

- Percakapan interaktif langsung dari terminal.
- Riwayat percakapan (context) dijaga otomatis selama sesi berjalan.
- Konfigurasi (API key, model, endpoint) diambil dari file `.env`, terpisah dari kode.
- Reasoning internal model diaktifkan (`enabled: True`) tapi disembunyikan dari output (`exclude: True`), dengan effort rendah agar hemat token dan waktu.
- System prompt yang mengarahkan model menjawab langsung ke inti, tanpa basa-basi.
- Penanganan error dasar jika request ke API gagal.

````

## Persyaratan

- Python 3.8+
- Library:
  - `requests`
  - `python-dotenv`

Instal dengan:

```bash
pip install requests python-dotenv
````

## Konfigurasi

1. Salin `.env.example` menjadi `.env`:

   ```bash
   cp .env.example .env
   ```

2. Buka `.env` dan isi dengan API key OpenRouter Anda:

   ```env
   OPENROUTER_API_KEY=api_key_openrouter_anda
   MODEL=poolside/laguna-xs.2:free
   API_URL=https://openrouter.ai/api/v1/chat/completions
   ```

   > Dapatkan API key di [openrouter.ai/keys](https://openrouter.ai/keys).

## Menjalankan Program

```bash
python chatbot.py
```

Contoh sesi:

```
==================================================
 Chatbot Sederhana (OpenRouter API)
 Ketik 'exit' atau 'quit' untuk keluar
==================================================

Anda: Ibu kota Jepang?
Bot: Tokyo

Anda: exit
Sampai jumpa!
```

Ketik `exit` atau `quit` untuk mengakhiri sesi.

## Cara Kerja Reasoning Laten

Program mengirim parameter berikut ke API pada setiap request:

```json
"reasoning": {
  "enabled": true,
  "exclude": true,
  "effort": "low"
}
```

- `enabled: true` — model tetap melakukan proses penalaran internal untuk meningkatkan akurasi jawaban.
- `exclude: true` — hasil penalaran tersebut **tidak** dikembalikan oleh API, sehingga tidak memakan token output dan tidak ditampilkan ke pengguna.
- `effort: "low"` — membatasi porsi reasoning yang digunakan model, agar lebih hemat token dan waktu respons lebih cepat.

Kombinasi ini, ditambah system prompt yang melarang kalimat pembuka/penutup, membuat chatbot hanya menampilkan jawaban akhir yang singkat dan padat.

## Troubleshooting

| Masalah                                            | Kemungkinan Penyebab                                       | Solusi                                                                                          |
| -------------------------------------------------- | ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `PERINGATAN: OPENROUTER_API_KEY tidak ditemukan`   | File `.env` tidak ada / salah lokasi / variabel salah nama | Pastikan `.env` ada di folder yang sama dengan `chatbot.py` dan berisi `OPENROUTER_API_KEY=...` |
| `[Error] Status code: 401`                         | API key salah atau tidak valid                             | Periksa kembali API key di [openrouter.ai/keys](https://openrouter.ai/keys)                     |
| `[Error] Status code: 404` / model tidak ditemukan | Nama model di `.env` salah atau model sudah tidak tersedia | Cek daftar model yang tersedia di [openrouter.ai/models](https://openrouter.ai/models)          |
| Respons kosong / `content: None`                   | Model tidak mendukung parameter `reasoning` tertentu       | Coba hapus atau sesuaikan bagian `reasoning` di `kirim_pesan()`                                 |

```
.env
```
