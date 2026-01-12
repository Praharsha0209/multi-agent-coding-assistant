"""
Configuration management for the Multi-Agent Coding Assistant
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class to manage API keys and settings"""
    
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')
        self.model_name = os.getenv('MODEL_NAME', 'gpt-4o-mini')
        
        if not self.api_key:
            raise ValueError(
                "OPENAI_API_KEY not found! "
                "Please create a .env file with your API key. "
                "See .env.example for reference."
            )
    
    def get_api_key(self):
        """Returns the OpenAI API key"""
        return self.api_key
    
    def get_model_name(self):
        """Returns the model name to use"""
        return self.model_name

# Create a singleton instance
config = Config()
