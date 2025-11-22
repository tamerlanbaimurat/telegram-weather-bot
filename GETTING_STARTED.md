# 🎯 Getting Started

Welcome to the **Telegram Weather Outfit Bot**! This guide will get you up and running in minutes.

## 📋 What You'll Need

1. **Telegram Account** (free)
2. **Telegram Bot Token** (get from @BotFather)
3. **OpenRouter API Key** (get from openrouter.ai)
4. **Python 3.10+**
5. **~5 minutes** of your time

## ⚡ 3-Step Quick Start

### Step 1️⃣: Get Your Credentials (2 min)

**Telegram Token:**

- Open Telegram → Search `@BotFather` → Send `/newbot` → Copy token

**OpenRouter Key:**

- Visit openrouter.ai → Sign up → Create API key → Add credits

### Step 2️⃣: Setup & Install (2 min)

```bash
cd /Users/tamerlanbaimurat/Documents/python/personal/telegram-weather

# Run interactive setup (recommended)
python setup.py

# OR manually create .env
echo "TELEGRAM_TOKEN=your_token_here" > .env
echo "OPENROUTER_API_KEY=your_key_here" >> .env
```

### Step 3️⃣: Start the Bot (1 min)

```bash
python bot.py
```

That's it! 🎉

## 📱 Using the Bot

1. Open Telegram
2. Find your bot
3. Send `/start`
4. Tap "📍 Share Location" button
5. See weather + outfit recommendations!

## 📚 Documentation Map

| Document                 | Purpose              | Time   |
| ------------------------ | -------------------- | ------ |
| **QUICKSTART.md**        | 5-minute setup guide | 5 min  |
| **README.md**            | Full documentation   | 15 min |
| **MODELS.md**            | Choose AI model      | 5 min  |
| **FAQ.md**               | Common questions     | varies |
| **PROJECT_STRUCTURE.md** | Understand codebase  | 10 min |

## 🚀 What Each Command Does

```
/start      - Welcome message & location button
/help       - Show available commands
/weather    - Get current weather
/outfit     - Get outfit recommendations
/wardrobe   - View your clothing items
```

## 🧪 Test Before Going Live

```bash
# Test all services without Telegram
python example_usage.py
```

This will:

- ✅ Fetch weather data
- ✅ Find relevant wardrobe items
- ✅ Generate AI recommendations

## 🛠️ First Steps After Setup

### 1. Customize Your Wardrobe

Edit `wardrobe_data.py` and add your actual clothing:

```python
{
    "name": "My Winter Coat",
    "type": "jacket",
    "description": "Warm winter coat",
    "temp_range": [-10, 5],
    "suitable_for": ["cold", "snow"],
}
```

### 2. Try Different Models (Optional)

Edit `config.py` to use a better model:

```python
OPENROUTER_MODEL = "gpt-oss-20b"  # Better recommendations
```

### 3. Invite Friends

Share bot username with others to use!

## ❓ Quick Troubleshooting

| Problem                  | Solution                                   |
| ------------------------ | ------------------------------------------ |
| Bot not responding       | Check `.env` file has tokens               |
| "ModuleNotFoundError"    | Run `pip install -r requirements.txt`      |
| Recommendations too slow | Use faster model: `mistral-7b-instruct`    |
| Wrong weather            | Make sure you shared location via Telegram |
| No API response          | Check OpenRouter has credits               |

## 📖 Learning Path

```
Day 1:
  ├─ Setup & run bot
  └─ Test with example_usage.py

Day 2:
  ├─ Read README.md
  ├─ Customize wardrobe
  └─ Try different models

Day 3+:
  ├─ Deploy to server
  ├─ Add custom features
  └─ Share with friends
```

## 🎯 Next Steps

1. **Read**: Check [QUICKSTART.md](QUICKSTART.md) for 5-minute setup
2. **Run**: Execute `python setup.py` for interactive setup
3. **Test**: Run `python example_usage.py` to verify everything works
4. **Use**: Start `python bot.py` and test in Telegram
5. **Customize**: Edit `wardrobe_data.py` with your clothes
6. **Explore**: Check [README.md](README.md) for advanced features

## 💡 Pro Tips

✨ **Speed**: Use `mistral-7b-instruct` for faster responses
💰 **Budget**: Use `llama-2-7b-chat` to minimize costs
🎨 **Quality**: Use `gpt-oss-20b` for best recommendations
📍 **Accuracy**: Add more items to `wardrobe_data.py`
⚡ **Performance**: Cache locations using Redis

## 🤝 Getting Help

1. Check [FAQ.md](FAQ.md) for common questions
2. Read [README.md](README.md) section by section
3. Run `python example_usage.py` to test services
4. Check error messages in console

## 🎓 Understanding the Architecture

```
User (Telegram)
    ↓ shares location
    ↓
[Telegram Server]
    ↓
[Your Bot] (bot.py)
    ├─→ Weather Service → Open-Meteo API
    ├─→ Wardrobe Service (RAG) → Semantic Search
    └─→ AI Service → OpenRouter API
    ↓
[Response to User]
    Temperature, Humidity, Wind, Precipitation
    + AI-powered outfit recommendations
```

## 🔐 Security Notes

✅ **Safe**:

- API keys stored in local `.env` (not in git)
- No data stored on external servers
- No personal data tracked
- Open source code (you control everything)

⚠️ **Be Careful**:

- Don't share your `.env` file
- Don't commit `.env` to git
- Keep API keys confidential
- Monitor OpenRouter usage/costs

## 📊 What You Get

After setup, you'll have:

- ✅ Fully functional Telegram bot
- ✅ Real-time weather data
- ✅ AI-powered outfit recommendations
- ✅ Customizable wardrobe
- ✅ RAG system for smart matching
- ✅ Beautiful Telegram interface
- ✅ Extensible codebase

## 🎉 You're Ready!

Everything is set up and ready to go:

1. Run `python setup.py` (interactive setup)
2. Run `python bot.py` (start bot)
3. Open Telegram and test it!

---

**Questions?** Check [FAQ.md](FAQ.md) | **More details?** Read [README.md](README.md) | **Deep dive?** See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

**Happy outfit suggestions! 👔👗👠**
