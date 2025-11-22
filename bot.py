"""
Main Telegram Weather Bot
"""
import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
    ConversationHandler,
)

from config import TELEGRAM_TOKEN
from weather_service import WeatherService
from wardrobe_service import WardrobeService
from openrouter_service import OpenRouterService
from metrics import (
    start_metrics_server,
    record_command,
    record_weather_request,
    record_recommendation,
    record_error,
    get_metrics_summary,
)

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Initialize services
weather_service = WeatherService()
wardrobe_service = WardrobeService()
openrouter_service = OpenRouterService()

# Conversation states
LOCATION_STATE = 1


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Start command handler"""
    welcome_message = """
👋 Welcome to Weather Outfit Assistant!

I can help you:
1. 📍 Get current weather based on your location
2. 👔 Get AI-powered outfit recommendations based on weather
3. 🎯 Suggest what to wear from your wardrobe

To get started, share your location with me using the button below, or send /help for more information.
"""
    
    # Create location sharing button
    location_button = KeyboardButton(text="📍 Share Location", request_location=True)
    reply_markup = ReplyKeyboardMarkup([[location_button]], one_time_keyboard=True)
    
    await update.message.reply_text(welcome_message, reply_markup=reply_markup)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Help command handler"""
    record_command("help")
    help_text = """
🤖 Weather Outfit Assistant - Help

Available Commands:
/start - Start the bot and share your location
/help - Show this help message
/weather - Get current weather
/outfit - Get outfit recommendations
/wardrobe - View your wardrobe items
/status - Show bot and system status

How to Use:
1. Share your location by tapping the "Share Location" button
2. The bot will fetch current weather data
3. Get AI-powered outfit recommendations based on:
   - Current weather conditions
   - Your available wardrobe
   - Temperature and comfort

Tips:
- Share your location whenever you want fresh weather data
- Customize your wardrobe by editing wardrobe_data.py
- The bot uses advanced AI to understand weather-clothing relationships
"""
    await update.message.reply_text(help_text)


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show bot and system status from Prometheus metrics"""
    try:
        record_command("status")
        metrics = get_metrics_summary()
        
        uptime_hours = metrics['uptime_seconds'] / 3600
        uptime_minutes = (metrics['uptime_seconds'] % 3600) / 60
        
        status_text = f"""
📊 Bot Status & Metrics
━━━━━━━━━━━━━━━━━━━━━━━━

⏰ Uptime: {int(uptime_hours)}h {int(uptime_minutes)}m

📈 Metrics:
• Weather Requests: {metrics['weather_requests']}
• Recommendations: {metrics['total_recommendations']}
• Errors: {metrics['total_errors']}
• Active Users: {metrics['active_users']}

🔗 Monitoring:
• Prometheus: http://localhost:9090
• Grafana: http://localhost:3000

✅ Status: Online & Running
"""
        await update.message.reply_text(status_text)
    except Exception as e:
        logger.error(f"Error in status command: {e}")
        record_error("status_command")
        await update.message.reply_text(
            "❌ Failed to retrieve status. Please try again later."
        )


async def handle_location(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle location message"""
    try:
        record_command("location")
        # Get location from user
        location = update.message.location
        latitude = location.latitude
        longitude = location.longitude

        # Send processing message
        await update.message.reply_text("🔍 Analyzing weather and wardrobe...")

        # Fetch weather data
        weather_data = weather_service.get_weather(latitude, longitude)

        if not weather_data:
            record_weather_request("failed")
            await update.message.reply_text(
                "❌ Failed to fetch weather data. Please try again later."
            )
            return
        
        record_weather_request("success")

        # Format weather information
        weather_description = weather_service.weather_description(
            weather_data.get("weather_code", 0)
        )
        
        weather_text = f"""
☀️ Current Weather
━━━━━━━━━━━━━━━━
🌡️ Temperature: {weather_data['temperature']}°C
💧 Humidity: {weather_data['humidity']}%
💨 Wind Speed: {weather_data['wind_speed']} km/h
🌧️ Precipitation: {weather_data['precipitation']}mm
☁️ Conditions: {weather_description}
⏰ Timezone: {weather_data['timezone']}
"""
        await update.message.reply_text(weather_text)

        # Get wardrobe context for RAG
        wardrobe_context = wardrobe_service.get_recommendations_context(weather_data)

        # Get AI recommendation
        await update.message.reply_text(
            "🤖 Generating outfit recommendations...\n(This may take a moment)"
        )

        recommendation = openrouter_service.get_wardrobe_recommendation(
            weather_data, wardrobe_context
        )

        if recommendation and recommendation.strip():
            record_recommendation("openrouter")
            outfit_text = f"""👔 *Your Outfit Recommendation*
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{recommendation}

💡 _Stay comfortable and safe in these weather conditions!_"""
            await update.message.reply_text(outfit_text, parse_mode="Markdown")
        else:
            logger.error(f"Received empty or None recommendation. Value: {repr(recommendation)}")
            record_error("recommendation_failed")
            await update.message.reply_text(
                "❌ Failed to generate recommendations. Please try again later."
            )

        # Provide next steps
        next_steps = "📍 Share your location again for updated recommendations or use /help for more options."
        location_button = KeyboardButton(text="📍 Share Location", request_location=True)
        reply_markup = ReplyKeyboardMarkup([[location_button]], one_time_keyboard=True)
        await update.message.reply_text(next_steps, reply_markup=reply_markup)

    except Exception as e:
        logger.error(f"Error handling location: {e}")
        record_error("location_handler")
        await update.message.reply_text(
            "❌ An error occurred while processing your location. Please try again."
        )


async def weather_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Weather command - ask for location"""
    text = "📍 Please share your location to get weather information."
    location_button = KeyboardButton(text="📍 Share Location", request_location=True)
    reply_markup = ReplyKeyboardMarkup([[location_button]], one_time_keyboard=True)
    await update.message.reply_text(text, reply_markup=reply_markup)


async def outfit_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Outfit command - ask for location"""
    text = "📍 Please share your location to get outfit recommendations based on current weather."
    location_button = KeyboardButton(text="📍 Share Location", request_location=True)
    reply_markup = ReplyKeyboardMarkup([[location_button]], one_time_keyboard=True)
    await update.message.reply_text(text, reply_markup=reply_markup)


async def wardrobe_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Display available wardrobe items"""
    wardrobe = wardrobe_service.wardrobe
    
    wardrobe_text = "👔 Your Wardrobe Items\n━━━━━━━━━━━━━━━━━━\n"
    
    # Group by type
    by_type = {}
    for item in wardrobe:
        item_type = item.get("type", "other")
        if item_type not in by_type:
            by_type[item_type] = []
        by_type[item_type].append(item)
    
    for item_type, items in by_type.items():
        wardrobe_text += f"\n📂 {item_type.title()}:\n"
        for item in items:
            temp_range = f"{item['temp_range'][0]}°C to {item['temp_range'][1]}°C"
            wardrobe_text += f"  • {item['name']} ({temp_range})\n"
            wardrobe_text += f"    └─ {item['description']}\n"
    
    wardrobe_text += "\n💡 Tip: Edit wardrobe_data.py to customize your wardrobe!"
    
    await update.message.reply_text(wardrobe_text)


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log errors"""
    logger.error(f"Exception: {context.error}")


def main() -> None:
    """Start the bot"""
    # Start Prometheus metrics server
    start_metrics_server()
    
    # Create application
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("status", status_command))
    application.add_handler(CommandHandler("weather", weather_command))
    application.add_handler(CommandHandler("outfit", outfit_command))
    application.add_handler(CommandHandler("wardrobe", wardrobe_command))

    # Handle location messages
    application.add_handler(
        MessageHandler(filters.LOCATION, handle_location)
    )

    # Error handler
    application.add_error_handler(error_handler)

    # Start the bot
    logger.info("Starting Telegram Weather Bot...")
    logger.info("Prometheus metrics available at http://localhost:8000/metrics")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()

