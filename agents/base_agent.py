"""
Base Agent Class
All agents inherit from this base class to ensure consistency
"""
from openai import OpenAI
from config.config import config
from typing import List, Dict

class BaseAgent:
    """Base class for all AI agents in the system"""
    
    def __init__(self, name: str, role: str, system_prompt: str):
        """
        Initialize the base agent
        
        Args:
            name: The name of the agent (e.g., "CodeAnalyzer")
            role: The role description (e.g., "Code Analysis Specialist")
            system_prompt: The system prompt that defines agent behavior
        """
        self.name = name
        self.role = role
        self.system_prompt = system_prompt
        self.client = OpenAI(api_key=config.get_api_key())
        self.model = config.get_model_name()
        self.conversation_history: List[Dict] = []
        
    def add_system_message(self):
        """Add the system prompt to conversation history"""
        if not self.conversation_history:
            self.conversation_history.append({
                "role": "system",
                "content": self.system_prompt
            })
    
    def send_message(self, message: str, max_tokens: int = 1000) -> str:
        """
        Send a message to the AI and get a response
        
        Args:
            message: The user message to send
            max_tokens: Maximum tokens in the response
            
        Returns:
            The AI's response as a string
        """
        # Ensure system message is present
        self.add_system_message()
        
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": message
        })
        
        # Get response from OpenAI
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.conversation_history,
            max_tokens=max_tokens,
            temperature=0.7
        )
        
        # Extract the assistant's response
        assistant_message = response.choices[0].message.content
        
        # Add to conversation history
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message
    
    def reset_conversation(self):
        """Clear the conversation history"""
        self.conversation_history = []
    
    def get_info(self) -> Dict:
        """Get information about this agent"""
        return {
            "name": self.name,
            "role": self.role,
            "model": self.model,
            "messages_count": len(self.conversation_history)
        }
    
    def __str__(self):
        return f"Agent({self.name} - {self.role})"
