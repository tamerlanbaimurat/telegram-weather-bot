#!/usr/bin/env python3
"""
Setup script for Telegram Weather Bot
Helps initialize the project and configure environment variables
"""

import os
import sys
from pathlib import Path


def create_env_file():
    """Create .env file with user input"""
    print("\n" + "="*60)
    print("🌤️  Telegram Weather Bot - Setup")
    print("="*60)
    
    env_path = Path(".env")
    
    # Check if .env already exists
    if env_path.exists():
        response = input("\n⚠️  .env file already exists. Overwrite? (y/N): ").lower()
        if response != "y":
            print("✅ Keeping existing .env file")
            return
    
    print("\n📝 Please provide your API credentials:")
    print("\nHow to get your credentials:")
    print("  1. Telegram Token:")
    print("     - Open Telegram → Search for @BotFather")
    print("     - Send /newbot and follow instructions")
    print("  2. OpenRouter API Key:")
    print("     - Visit https://openrouter.ai")
    print("     - Sign up and generate API key")
    
    # Get Telegram token
    print("\n" + "-"*60)
    telegram_token = input("\n🔐 Enter your TELEGRAM_TOKEN: ").strip()
    
    if not telegram_token:
        print("❌ Telegram token is required!")
        return False
    
    # Get OpenRouter API key
    openrouter_key = input("🔐 Enter your OPENROUTER_API_KEY: ").strip()
    
    if not openrouter_key:
        print("❌ OpenRouter API key is required!")
        return False
    
    # Optional: Get model preference
    print("\n📦 Available Models (press Enter to use default):")
    print("  - meta-llm/llama-2-7b-chat (default)")
    print("  - gpt-oss-20b")
    print("  - mistral-7b-instruct")
    
    model = input("\nModel choice: ").strip() or "meta-llm/llama-2-7b-chat"
    
    # Create .env content
    env_content = f"""# Telegram Bot Configuration
TELEGRAM_TOKEN={telegram_token}

# OpenRouter API Configuration
OPENROUTER_API_KEY={openrouter_key}

# Model to use
OPENROUTER_MODEL={model}

# Logging level
LOG_LEVEL=INFO
"""
    
    # Write .env file
    try:
        with open(env_path, "w") as f:
            f.write(env_content)
        print("\n✅ .env file created successfully!")
        return True
    except IOError as e:
        print(f"\n❌ Error creating .env file: {e}")
        return False


def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 10):
        print(f"\n❌ Python 3.10+ required (you have {sys.version})")
        return False
    return True


def install_dependencies():
    """Install required dependencies"""
    print("\n" + "-"*60)
    response = input("\n📦 Install dependencies? (Y/n): ").lower()
    
    if response != "n":
        print("\n📥 Installing packages from requirements.txt...")
        os.system(f"{sys.executable} -m pip install -r requirements.txt")
        print("✅ Dependencies installed!")
        return True
    return False


def test_imports():
    """Test if all required packages can be imported"""
    print("\n" + "-"*60)
    print("\n🧪 Testing imports...")
    
    required_packages = {
        "telegram": "python-telegram-bot",
        "requests": "requests",
        "dotenv": "python-dotenv",
        "openai": "openai",
        "numpy": "numpy",
        "sentence_transformers": "sentence-transformers",
    }
    
    all_good = True
    for package, pip_name in required_packages.items():
        try:
            __import__(package)
            print(f"  ✅ {pip_name}")
        except ImportError:
            print(f"  ❌ {pip_name} - Run: pip install {pip_name}")
            all_good = False
    
    return all_good


def customize_wardrobe():
    """Offer to customize wardrobe"""
    print("\n" + "-"*60)
    response = input("\n👔 Customize your wardrobe? (y/N): ").lower()
    
    if response == "y":
        print("\n📝 Edit wardrobe_data.py to add your clothing items.")
        print("   Each item should have:")
        print("   - name: Item name")
        print("   - type: 'top', 'jacket', 'bottom', 'shoes', or 'accessory'")
        print("   - description: Brief description")
        print("   - temp_range: [min_temp, max_temp] in Celsius")
        print("   - suitable_for: List of weather conditions")
        
        response = input("\n📂 Open wardrobe_data.py in editor? (y/N): ").lower()
        if response == "y":
            os.system("open wardrobe_data.py")  # macOS
            # For other systems:
            # os.system("gedit wardrobe_data.py")  # Linux
            # os.system("notepad wardrobe_data.py")  # Windows


def show_next_steps():
    """Show next steps"""
    print("\n" + "="*60)
    print("✅ Setup Complete!")
    print("="*60)
    
    print("\n🚀 Next Steps:")
    print("1. Test the services:")
    print("   python example_usage.py")
    print("\n2. Customize your wardrobe:")
    print("   - Edit wardrobe_data.py")
    print("   - Add your own clothing items")
    print("\n3. Start the bot:")
    print("   python bot.py")
    print("\n4. In Telegram:")
    print("   - Find your bot")
    print("   - Send /start")
    print("   - Share your location")
    print("   - Get outfit recommendations!")
    
    print("\n📚 Documentation:")
    print("   - README.md - Full documentation")
    print("   - QUICKSTART.md - Quick start guide")
    
    print("\n💡 Tips:")
    print("   - Try different locations to test weather data")
    print("   - Customize recommendation prompts in openrouter_service.py")
    print("   - Check logs for debugging")
    print("\n")


def main():
    """Run setup"""
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        sys.exit(1)
    
    # Test imports or offer to install
    if not test_imports():
        if not install_dependencies():
            print("\n⚠️  Please install dependencies manually:")
            print("   pip install -r requirements.txt")
        else:
            test_imports()
    
    # Offer to customize wardrobe
    customize_wardrobe()
    
    # Show next steps
    show_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup cancelled by user")
        sys.exit(1)

