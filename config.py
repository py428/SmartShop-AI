"""
Configuration Management
Centralized configuration for SmartShop AI
"""

import os
from typing import Optional
from dataclasses import dataclass
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


@dataclass
class APIConfig:
    """API Configuration"""
    groq_api_key: str
    elevenlabs_api_key: str
    rapidapi_key: Optional[str] = None
    amazon_affiliate_tag: str = "smartshop-20"
    bestbuy_api_key: Optional[str] = None


@dataclass
class AppConfig:
    """Application Configuration"""
    product_niche: str = "tech-gadgets"
    max_conversation_history: int = 10
    enable_voice_mode: bool = True
    database_url: str = "sqlite:///smartshop.db"
    
    # Server settings
    server_host: str = "0.0.0.0"
    server_port: int = 7860
    enable_sharing: bool = False
    debug_mode: bool = True
    
    # Product search settings
    max_product_results: int = 5
    default_currency: str = "USD"
    
    # LLM settings
    llm_model: str = "llama-3.3-70b-versatile"
    llm_temperature: float = 0.7
    llm_max_tokens: int = 1000
    
    # Voice settings
    stt_model: str = "whisper-large-v3"
    tts_voice: str = "Aria"
    tts_model: str = "eleven_turbo_v2"


class Config:
    """Main configuration class"""
    
    def __init__(self):
        self.api = self._load_api_config()
        self.app = self._load_app_config()
        self._validate_config()
    
    def _load_api_config(self) -> APIConfig:
        """Load API configuration from environment"""
        return APIConfig(
            groq_api_key=os.getenv("GROQ_API_KEY", ""),
            elevenlabs_api_key=os.getenv("ELEVEN_API_KEY", ""),
            rapidapi_key=os.getenv("RAPIDAPI_KEY"),
            amazon_affiliate_tag=os.getenv("AMAZON_AFFILIATE_TAG", "smartshop-20"),
            bestbuy_api_key=os.getenv("BESTBUY_API_KEY"),
        )
    
    def _load_app_config(self) -> AppConfig:
        """Load application configuration from environment"""
        return AppConfig(
            product_niche=os.getenv("PRODUCT_NICHE", "tech-gadgets"),
            max_conversation_history=int(os.getenv("MAX_CONVERSATION_HISTORY", "10")),
            enable_voice_mode=os.getenv("ENABLE_VOICE_MODE", "true").lower() == "true",
            database_url=os.getenv("DATABASE_URL", "sqlite:///smartshop.db"),
            
            # Override with environment variables if present
            server_port=int(os.getenv("PORT", "7860")),
            debug_mode=os.getenv("DEBUG", "true").lower() == "true",
        )
    
    def _validate_config(self):
        """Validate required configuration"""
        if not self.api.groq_api_key:
            raise ValueError("GROQ_API_KEY is required. Please set it in your .env file.")
        
        if not self.api.elevenlabs_api_key:
            print("⚠️  Warning: ELEVEN_API_KEY not set. Voice output will use gTTS fallback.")
        
        if not self.api.rapidapi_key or self.api.rapidapi_key == "your_rapidapi_key_here":
            print("⚠️  Warning: RAPIDAPI_KEY not configured. Using mock product data.")
    
    def get_niche_config(self) -> dict:
        """Get niche-specific configuration"""
        niche_configs = {
            "tech-gadgets": {
                "display_name": "Tech Gadgets",
                "categories": ["electronics", "computers", "smartphones", "wearables"],
                "price_ranges": [(0, 100), (100, 500), (500, 1000), (1000, 3000)],
            },
            "sneakers": {
                "display_name": "Sneakers & Athletic Shoes",
                "categories": ["running", "basketball", "casual", "limited-edition"],
                "price_ranges": [(0, 75), (75, 150), (150, 250), (250, 500)],
            },
            "travel": {
                "display_name": "Travel Gear",
                "categories": ["luggage", "backpacks", "accessories", "tech"],
                "price_ranges": [(0, 50), (50, 150), (150, 300), (300, 600)],
            },
        }
        
        return niche_configs.get(
            self.app.product_niche,
            niche_configs["tech-gadgets"]
        )
    
    def print_config_summary(self):
        """Print configuration summary"""
        print("\n" + "="*60)
        print("🛍️  SmartShop AI Configuration")
        print("="*60)
        print(f"📍 Niche: {self.app.product_niche}")
        print(f"🌐 Server: {self.app.server_host}:{self.app.server_port}")
        print(f"🤖 LLM Model: {self.app.llm_model}")
        print(f"🎤 Voice Mode: {'Enabled' if self.app.enable_voice_mode else 'Disabled'}")
        print(f"🔑 API Keys:")
        print(f"   - GROQ: {'✅ Configured' if self.api.groq_api_key else '❌ Missing'}")
        print(f"   - ElevenLabs: {'✅ Configured' if self.api.elevenlabs_api_key else '⚠️  Using fallback'}")
        print(f"   - RapidAPI: {'✅ Configured' if self.api.rapidapi_key and self.api.rapidapi_key != 'your_rapidapi_key_here' else '⚠️  Using mock data'}")
        print(f"💰 Affiliate Tag: {self.api.amazon_affiliate_tag}")
        print("="*60 + "\n")


# Global configuration instance
config = Config()


# Example usage
if __name__ == "__main__":
    config.print_config_summary()
    
    print("\nNiche Configuration:")
    niche_config = config.get_niche_config()
    print(f"Display Name: {niche_config['display_name']}")
    print(f"Categories: {', '.join(niche_config['categories'])}")
    print(f"Price Ranges: {niche_config['price_ranges']}")
