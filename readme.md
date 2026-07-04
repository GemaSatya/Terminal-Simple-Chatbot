# Simple Chatbot (OpenRouter API)

A simple terminal-based chatbot in Python that connects to the [OpenRouter API](https://openrouter.ai/). Supports latent reasoning (the model's thinking process is hidden), keeping output short and token-efficient.

## Features

- Interactive conversation directly from the terminal.
- Conversation history (context) is kept automatically for the duration of the session.
- Configuration (API key, model, endpoint) is loaded from a `.env` file, kept separate from the code.
- The model's internal reasoning is enabled (`enabled: True`) but hidden from the output (`exclude: True`), with low effort to save tokens and time.
- A system prompt that directs the model to answer straight to the point, with no filler.
- Basic error handling if the API request fails.

## Requirements

- Python 3.8+
- Libraries:
  - `requests`
  - `python-dotenv`

Install with:

```bash
pip install requests python-dotenv
```

## Configuration

1. Create .env file

2. Open `.env` and fill in your OpenRouter API key:

   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key
   MODEL=poolside/laguna-xs.2:free
   API_URL=https://openrouter.ai/api/v1/chat/completions
   ```

   > Get an API key at [openrouter.ai/keys](https://openrouter.ai/keys).

## Running the Program

```bash
python chatbot.py
```

Example session:

```
==================================================
 Simple Chatbot (OpenRouter API)
 Type 'exit' or 'quit' to leave
==================================================

You: What is the capital of Japan?
Bot: Tokyo

You: exit
Goodbye!
```

Type `exit` or `quit` to end the session.

## How Latent Reasoning Works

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

Combined with a system prompt that forbids opening/closing filler phrases, this makes the chatbot display only a short, to-the-point final answer.

## Troubleshooting

| Issue                                        | Possible Cause                                                 | Solution                                                                                     |
| -------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| API key not found warning                    | `.env` file missing / wrong location / wrong variable name     | Make sure `.env` is in the same folder as `chatbot.py` and contains `OPENROUTER_API_KEY=...` |
| `[Error] Status code: 401`                   | Invalid or incorrect API key                                   | Double-check your API key at [openrouter.ai/keys](https://openrouter.ai/keys)                |
| `[Error] Status code: 404` / model not found | Wrong model name in `.env` or the model is no longer available | Check the list of available models at [openrouter.ai/models](https://openrouter.ai/models)   |
| Empty response / `content: None`             | The model doesn't support the `reasoning` parameter            | Try removing or adjusting the `reasoning` section in `kirim_pesan()`                         |

```
.env
```
