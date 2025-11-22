"""
Sample wardrobe database
Users can extend this with their own items
"""

SAMPLE_WARDROBE = [
    {
        "id": 1,
        "name": "Light T-shirt",
        "type": "top",
        "description": "Cotton t-shirt, lightweight and breathable",
        "temp_range": [20, 35],
        "suitable_for": ["clear", "partly cloudy"],
    },
    {
        "id": 2,
        "name": "Winter Coat",
        "type": "jacket",
        "description": "Heavy insulated winter coat for cold weather",
        "temp_range": [-10, 5],
        "suitable_for": ["snow", "foggy", "cold"],
    },
    {
        "id": 3,
        "name": "Rain Jacket",
        "type": "jacket",
        "description": "Waterproof rain jacket",
        "temp_range": [5, 20],
        "suitable_for": ["rain", "drizzle"],
    },
    {
        "id": 4,
        "name": "Hoodie",
        "type": "top",
        "description": "Comfortable hoodie for cool weather",
        "temp_range": [10, 20],
        "suitable_for": ["cloudy", "cool"],
    },
    {
        "id": 5,
        "name": "Shorts",
        "type": "bottom",
        "description": "Lightweight shorts for summer",
        "temp_range": [25, 40],
        "suitable_for": ["clear", "hot"],
    },
    {
        "id": 6,
        "name": "Jeans",
        "type": "bottom",
        "description": "Classic blue jeans",
        "temp_range": [10, 25],
        "suitable_for": ["mild", "cool"],
    },
    {
        "id": 7,
        "name": "Thermal Leggings",
        "type": "bottom",
        "description": "Warm thermal leggings for winter",
        "temp_range": [-5, 10],
        "suitable_for": ["cold", "winter"],
    },
    {
        "id": 8,
        "name": "Sneakers",
        "type": "shoes",
        "description": "Comfortable sports sneakers",
        "temp_range": [-10, 35],
        "suitable_for": ["any"],
    },
    {
        "id": 9,
        "name": "Rain Boots",
        "type": "shoes",
        "description": "Waterproof boots for rainy days",
        "temp_range": [0, 20],
        "suitable_for": ["rain", "wet"],
    },
    {
        "id": 10,
        "name": "Sunhat",
        "type": "accessory",
        "description": "Hat for sun protection",
        "temp_range": [20, 40],
        "suitable_for": ["sunny", "hot"],
    },
    {
        "id": 11,
        "name": "Umbrella",
        "type": "accessory",
        "description": "Umbrella for rain protection",
        "temp_range": [5, 25],
        "suitable_for": ["rain", "drizzle"],
    },
    {
        "id": 12,
        "name": "Scarf",
        "type": "accessory",
        "description": "Wool scarf for warmth",
        "temp_range": [-10, 10],
        "suitable_for": ["cold", "winter"],
    },
]


def get_wardrobe() -> list:
    """Get the sample wardrobe database"""
    return SAMPLE_WARDROBE


def add_wardrobe_item(item: dict) -> None:
    """
    Add a custom wardrobe item to the database
    
    Args:
        item: Dictionary with item details
    """
    item["id"] = max([w["id"] for w in SAMPLE_WARDROBE]) + 1
    SAMPLE_WARDROBE.append(item)

