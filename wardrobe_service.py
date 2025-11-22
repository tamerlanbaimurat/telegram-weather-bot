"""
Wardrobe recommendation service (simplified for Fly.io)
"""
import logging
from typing import List, Dict
from wardrobe_data import get_wardrobe

logger = logging.getLogger(__name__)


class WardrobeService:
    """Service for wardrobe recommendations"""

    def __init__(self):
        """Initialize the wardrobe service"""
        try:
            self.wardrobe = get_wardrobe()
            logger.info("Wardrobe service initialized successfully")
        except Exception as e:
            logger.error(f"Error initializing wardrobe service: {e}")
            raise

    def filter_by_temperature(
        self, items: List[Dict], temperature: float
    ) -> List[Dict]:
        """Filter items by temperature range"""
        filtered = [
            item
            for item in items
            if item["temp_range"][0] <= temperature <= item["temp_range"][1]
        ]
        return filtered if filtered else items

    def get_recommendations_context(
        self, weather_data: Dict, top_k: int = 10
    ) -> str:
        """Generate context for RAG - formatted wardrobe items based on weather"""
        try:
            temperature = weather_data.get("temperature", 20)
            
            # Filter items by temperature
            temp_suitable_items = self.filter_by_temperature(self.wardrobe, temperature)
            filtered_items = temp_suitable_items[:min(len(temp_suitable_items), top_k)]
            
            # Format as context
            context = "Available wardrobe items:\n"
            for item in filtered_items:
                context += f"- {item['name']}: {item['description']} (Type: {item['type']})\n"

            logger.info(f"Generated context with {len(filtered_items)} items")
            return context

        except Exception as e:
            logger.error(f"Error generating recommendations context: {e}")
            return "Available wardrobe items:\n- Suitable clothing based on conditions"