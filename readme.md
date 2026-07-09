# GotchuAI Chatbot (OpenRouter API)

A supportive chatbot powered by the [OpenRouter API](https://openrouter.ai/), with a Flask backend (`main.py`) and a browser-based chat UI (`index.html`).

Latent reasoning is used (the model's thinking process is hidden), keeping answers short and token-efficient, with configuration kept separate from the code via `.env`.

## Features

- Interactive conversation in the browser, backed by a local Flask API.
- Conversation history (context) is kept for the duration of the session and sent with each request.
- Configuration (API key, model, endpoint) is loaded from a `.env` file, kept separate from the code.
- The model's internal reasoning is enabled (`enabled: true`) but hidden from the output (`exclude: true`), with low effort to save tokens and time.
- A system prompt that directs the model to answer in a warm, natural, plain-text style — no markdown, no filler.
- Basic error handling if the API request fails.

## Project structure

```
.
├── main.py           # Flask backend (chat logic + API endpoints)
├── index.html          # browser chat UI, talks to main.py
├── .env.example        # template for your own .env
├── .gitignore
└── README.md
```

## Requirements

- Python 3.8+
- Libraries:
  - `requests`
  - `python-dotenv`
  - `flask`
  - `flask-cors`

Install with:

```bash
pip install requests python-dotenv flask flask-cors
```

## Configuration

1. Copy `.env.example` to `.env`:

   ```bash
   cp .env.example .env
   ```

2. Open `.env` and fill in your OpenRouter API key:

   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key
   MODEL=poolside/laguna-xs.2:free
   API_URL=https://openrouter.ai/api/v1/chat/completions
   ```

   > Get an API key at [openrouter.ai/keys](https://openrouter.ai/keys).

   `.env` is listed in `.gitignore` and should never be committed — see the "Privacy & GitHub" section below.

## Running the program

1. Start the backend:

   ```bash
   python main.py
   ```

   It runs on `http://127.0.0.1:5000` and exposes `POST /api/chat` and `GET /api/health`. Keep this terminal running.

2. Open `index.html` in your browser (double-click it, or right-click → Open with browser).
   No separate web server is needed for the HTML — it talks to `main.py` directly via `fetch`.

The status dot next to "GotchuAI Assistant" turns red and shows "Backend unavailable" if the page can't reach `main.py` — that's your signal to check the backend terminal.

## How latent reasoning works

On every request, the program sends the following parameter to the API:

```json
"reasoning": {
  "enabled": true,
  "exclude": true,
  "effort": "low"
}
```

- `enabled: true` — the model still performs internal reasoning to improve answer accuracy.
- `exclude: true` — that reasoning output is **not** returned by the API, so it doesn't consume output tokens and isn't shown to the user.
- `effort: "low"` — limits how much reasoning budget the model uses, saving tokens and reducing response time.

Combined with a system prompt that asks for a plain, conversational style, this makes the chatbot display only a short, warm, to-the-point final answer.

## Troubleshooting

| Issue                                        | Possible Cause                                                 | Solution                                                                                   |
| -------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| API key not found warning                    | `.env` file missing / wrong location / wrong variable name     | Make sure `.env` is in the same folder as `main.py` and contains `OPENROUTER_API_KEY=...`  |
| `[Error] Status code: 401`                   | Invalid or incorrect API key                                   | Double-check your API key at [openrouter.ai/keys](https://openrouter.ai/keys)              |
| `[Error] Status code: 404` / model not found | Wrong model name in `.env` or the model is no longer available | Check the list of available models at [openrouter.ai/models](https://openrouter.ai/models) |
| Empty response / `content: None`             | The model doesn't support the `reasoning` parameter            | Try removing or adjusting the `reasoning` section in `kirim_pesan()`                       |
| "Backend unavailable" in the web UI          | `main.py` isn't running, or CORS is blocked                    | Start `main.py` first, then open/refresh `index.html`                                      |

## Privacy & GitHub

Before pushing this project to GitHub:

- `.env` is already excluded via `.gitignore` — double-check with `git status` that it never appears in a commit.
- Only `.env.example` (placeholder values) should be committed.
- If an API key was ever committed by mistake, treat it as compromised: regenerate it at [openrouter.ai/keys](https://openrouter.ai/keys) and clean the git history before pushing again.
