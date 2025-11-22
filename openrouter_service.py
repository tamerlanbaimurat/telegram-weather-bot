"""
OpenRouter API service for AI-powered recommendations
Using official OpenAI Python client library
"""
import logging
from typing import Optional
from openai import OpenAI
import httpx
from config import OPENROUTER_API_KEY, OPENROUTER_API_URL, OPENROUTER_MODEL

logger = logging.getLogger(__name__)


class OpenRouterService:
    """Service to interact with OpenRouter API using OpenAI client"""

    def __init__(self, model: Optional[str] = None):
        """
        Initialize OpenRouter service with OpenAI client

        Args:
            model: Model to use (optional, defaults to config setting)
        """
        try:
            # Create a custom HTTP client without proxies to avoid compatibility issues
            http_client = httpx.Client(
                mounts={
                    "http://": httpx.HTTPTransport(proxy=None),
                    "https://": httpx.HTTPTransport(proxy=None),
                }
            )
            
            self.client = OpenAI(
                base_url=OPENROUTER_API_URL,
                api_key=OPENROUTER_API_KEY,
                http_client=http_client,
            )
            self.model = model or OPENROUTER_MODEL
            logger.info(f"OpenRouter service initialized with model: {self.model}")
            
        except Exception as e:
            logger.error(f"Failed to initialize OpenRouter service: {e}")
            raise

    def get_wardrobe_recommendation(
        self, weather_data: dict, wardrobe_context: str
    ) -> Optional[str]:
        """
        Get AI-powered wardrobe recommendations using OpenRouter

        Args:
            weather_data: Dictionary with current weather information
            wardrobe_context: Context string with available wardrobe items (for RAG)

        Returns:
            AI recommendation or None if request fails
        """
        try:
            temperature = weather_data.get("temperature", 20)
            humidity = weather_data.get("humidity", 50)
            wind_speed = weather_data.get("wind_speed", 0)
            precipitation = weather_data.get("precipitation", 0)

            # Build the prompt with weather and wardrobe context
            prompt = f"""Based on the current weather conditions, recommend what to wear. Use the available wardrobe items when possible, but suggest general alternatives if specific items aren't available.

Current Weather:
- Temperature: {temperature}°C
- Humidity: {humidity}%
- Wind Speed: {wind_speed} km/h
- Precipitation: {precipitation}mm

{wardrobe_context}

REQUIRED FORMAT:

**🧥 Outerwear:**
• [Recommend from available wardrobe OR suggest a general type]

**👕 Top Layer:**
• [Recommend from available wardrobe OR suggest a general type]

**👖 Bottoms:**
• [Recommend from available wardrobe OR suggest a general type]

**👟 Footwear:**
• [Recommend from available wardrobe OR suggest a general type]

**🧤 Accessories:**
• [List items from wardrobe OR suggest essential accessories for this weather]

**💡 Tip:**
• [One practical tip based on the weather]

FORMATTING RULES:
- Each category starts with emoji + **bold header**
- Use bullet points (•) for items
- If a wardrobe item is available, recommend it specifically
- If no wardrobe item matches, suggest a practical general recommendation
- Keep each point to one line
- Be concise and helpful
- DO NOT use tables or pipes (|)"""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful fashion advisor that recommends clothing based on weather conditions and available wardrobe items.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.7,
                max_tokens=500,
            )

            recommendation = response.choices[0].message.content
            
            # Log the actual recommendation for debugging
            if recommendation:
                logger.info(f"Successfully received recommendation from OpenRouter using model {self.model}")
                logger.debug(f"Recommendation length: {len(recommendation)} chars")
            else:
                logger.warning(f"Received empty recommendation from OpenRouter")
                
            return recommendation

        except Exception as e:
            logger.error(f"Error getting wardrobe recommendation: {e}")
            return None

    def list_available_models(self) -> Optional[list]:
        """
        List available models on OpenRouter

        Returns:
            List of available models or None if request fails
        """
        try:
            models = self.client.models.list()
            logger.info(f"Retrieved available models from OpenRouter")
            return models

        except Exception as e:
            logger.error(f"Error retrieving available models: {e}")
            return None
