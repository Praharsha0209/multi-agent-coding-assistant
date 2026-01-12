"""
Test script to verify OpenAI API connection
Run this first to make sure everything is set up correctly!
"""
import sys
import os

# Add parent directory to path so we can import config
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from openai import OpenAI
from config.config import config
from colorama import Fore, Style, init

# Initialize colorama for colored output
init()

def test_api_connection():
    """Test the OpenAI API connection with a simple request"""
    
    print(f"{Fore.CYAN}🚀 Testing OpenAI API Connection...{Style.RESET_ALL}\n")
    
    try:
        # Initialize OpenAI client
        client = OpenAI(api_key=config.get_api_key())
        model = config.get_model_name()
        
        print(f"{Fore.YELLOW}Using model: {model}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Sending test message...{Style.RESET_ALL}\n")
        
        # Make a simple API call
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful coding assistant."
                },
                {
                    "role": "user",
                    "content": "Say 'Hello! API is working!' and tell me one interesting fact about Python programming."
                }
            ],
            max_tokens=100,
            temperature=0.7
        )
        
        # Extract the response
        ai_response = response.choices[0].message.content
        
        print(f"{Fore.GREEN}✅ SUCCESS! API is working!{Style.RESET_ALL}\n")
        print(f"{Fore.CYAN}AI Response:{Style.RESET_ALL}")
        print(f"{ai_response}\n")
        
        # Show token usage
        print(f"{Fore.YELLOW}📊 Token Usage:{Style.RESET_ALL}")
        print(f"   Input tokens: {response.usage.prompt_tokens}")
        print(f"   Output tokens: {response.usage.completion_tokens}")
        print(f"   Total tokens: {response.usage.total_tokens}")
        
        # Estimate cost (approximate for gpt-4o-mini)
        input_cost = (response.usage.prompt_tokens / 1_000_000) * 0.15
        output_cost = (response.usage.completion_tokens / 1_000_000) * 0.60
        total_cost = input_cost + output_cost
        print(f"   Estimated cost: ${total_cost:.6f}\n")
        
        print(f"{Fore.GREEN}🎉 Everything is set up correctly!{Style.RESET_ALL}")
        print(f"{Fore.GREEN}You're ready to build your Multi-Agent Coding Assistant!{Style.RESET_ALL}\n")
        
        return True
        
    except Exception as e:
        print(f"{Fore.RED}❌ ERROR: {str(e)}{Style.RESET_ALL}\n")
        print(f"{Fore.YELLOW}Troubleshooting tips:{Style.RESET_ALL}")
        print("1. Make sure you created a .env file (copy from .env.example)")
        print("2. Check that your OPENAI_API_KEY is correct in the .env file")
        print("3. Verify you have billing set up on OpenAI platform")
        print("4. Make sure you installed dependencies: pip install -r requirements.txt\n")
        return False

if __name__ == "__main__":
    test_api_connection()
