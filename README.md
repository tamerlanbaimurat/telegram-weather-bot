# 🌤️ Telegram Weather Outfit Bot

> ⚠️ Work in progress — expect rapid changes to commands, infrastructure, and documentation.

AI-powered outfit suggestions that combine real-time weather data with your wardrobe through a lightweight Retrieval-Augmented Generation (RAG) pipeline.

## Why this bot?

- Weather-aware recommendations using Open-Meteo.
- Wardrobe-aware prompts built from semantic search on your clothes.
- Deploys anywhere: laptop, Docker, Fly.io.
- Fully open source and easy to customize.

## ⚡ Quick Start

### Prerequisites

- Python 3.10+
- Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
- OpenRouter API key (from [openrouter.ai](https://openrouter.ai))

### Setup & Run (Local)

```bash
git clone <repo> telegram-weather
cd telegram-weather
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # add TELEGRAM_TOKEN + OPENROUTER_API_KEY
python bot.py
```

### Docker Compose

```bash
cp .env.example .env   # add your tokens
docker-compose up -d
# Bot: talk to it on Telegram
# Metrics: http://localhost:8000/metrics
# Prometheus: http://localhost:9090
# Grafana: http://localhost:3000 (admin/admin)
```

## 🚀 Deployment Options

### Local development

- Edit `wardrobe_data.py` with your clothing items.
- Adjust prompt/model in `openrouter_service.py` / `config.py`.
- Use `python example_usage.py` to test the pipeline without Telegram.

### Docker Compose (self-hosted)

- Ships Prometheus + Grafana alongside the bot.
- `docker-compose logs -f bot` to debug.

### Fly.io (managed runtime)

Fly configuration lives in `fly.toml`. Minimal steps:

```bash
brew install flyctl           # or download from fly.io
fly auth login
fly launch --no-deploy        # reuses fly.toml values
fly secrets set TELEGRAM_TOKEN=xxx OPENROUTER_API_KEY=yyy
fly deploy
```

Fly will keep the bot alive 24/7, expose ports 80/443, and run the `/metrics` health check defined in the config.

## 🤖 Telegram Commands

| Command     | Purpose                              |
| ----------- | ------------------------------------ |
| `/start`    | Welcome + prompt to share location   |
| `/help`     | Quick instructions                   |
| `/weather`  | Current weather snapshot             |
| `/outfit`   | AI-generated outfit recommendations  |
| `/wardrobe` | Show wardrobe items from the dataset |
| `/status`   | Metrics summary + monitoring links   |

## 🔧 Configuration

`config.py` reads the following environment variables:

```env
TELEGRAM_TOKEN=your_bot_token        # required
OPENROUTER_API_KEY=your_api_key      # required
OPENROUTER_MODEL=gpt-oss-20b         # optional default model
LOG_LEVEL=INFO                       # optional
GRAFANA_USER=admin                   # optional
GRAFANA_PASSWORD=admin               # optional
```

Customize wardrobe items in `wardrobe_data.py`:

```python
{
    "name": "Rain Shell",
    "type": "jacket",
    "description": "Lightweight waterproof shell",
    "temp_range": [5, 18],
    "suitable_for": ["rain", "windy"],
}
```

Swap models in `config.py` (e.g., `"mistral-7b-instruct"` for speed or `"openai/gpt-4"` for quality).

## 📊 Monitoring & Metrics

- Bot exposes Prometheus metrics on `http://localhost:8000/metrics`.
- Shipping grafana+prometheus via Docker Compose.
- Key metrics: `weather_requests_total`, `wardrobe_recommendations_total`, `bot_commands_total`, `bot_errors_total`, `recommendation_latency_seconds`, `bot_uptime_seconds`.
- `/status` command summarizes uptime, request counts, and monitoring links.

## 🐛 Quick Troubleshooting

- **Bot silent?** Ensure `.env` has valid tokens and the process is running. Try `python bot.py` (local) or `docker-compose logs bot`.
- **No outfit suggestions?** Confirm OpenRouter key has credit and your wardrobe items cover the weather range.
- **Metrics missing?** Check `http://localhost:8000/metrics` and ensure Prometheus is pointed at it.
- **Fly deployment failing?** Run `fly doctor`, then re-run `fly deploy` after confirming secrets were set.

## 📜 License

Open source — adapt, remix, and deploy wherever you like.
